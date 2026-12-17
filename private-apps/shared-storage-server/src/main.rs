//! shared-storage-server
//!
//! A tiny LAN file drop: anyone on the network opens http://<host>:8080,
//! enters a name, and uploads files (raw bytes, streamed straight to disk).
//! Files are stored as "<Name> - <original filename>" and browsed as a
//! Drive-style grid with thumbnails (images, videos, PDFs).

use std::{
    collections::hash_map::DefaultHasher,
    hash::{Hash, Hasher},
    io,
    path::{Path, PathBuf},
    process::Stdio,
    sync::{
        atomic::{AtomicU64, Ordering},
        Arc,
    },
    time::{Duration, UNIX_EPOCH},
};

use axum::{
    body::Body,
    extract::{DefaultBodyLimit, Path as AxPath, Query, Request, State},
    http::{header, HeaderMap, HeaderValue, StatusCode},
    middleware::{self, Next},
    response::{Html, IntoResponse, Response},
    routing::{get, post},
    Json, Router,
};
use clap::Parser;
use futures_util::StreamExt;
use serde::{Deserialize, Serialize};
use tokio::{
    fs,
    io::{AsyncWriteExt, BufWriter},
    process::Command,
    sync::Semaphore,
};
use tower_http::services::ServeDir;

const INDEX_HTML: &str = include_str!("../index.html");
const THUMB_SIZE: u32 = 360;
/// Linux limits a single path component to 255 bytes; stay a little below.
const MAX_NAME_BYTES: usize = 240;

#[derive(Parser, Debug)]
#[command(version, about = "LAN file drop with a Drive-style browser UI")]
struct Args {
    /// Address to listen on
    #[arg(long, default_value = "0.0.0.0:8080")]
    bind: String,

    /// Folder where uploads are stored and served from
    /// (default: ~/shared-folder of the user running the server)
    #[arg(long)]
    dir: Option<PathBuf>,

    /// Where generated thumbnails are cached (never inside the shared folder)
    #[arg(long)]
    thumb_dir: Option<PathBuf>,

    /// Maximum size of a single file, in GiB
    #[arg(long, default_value_t = 5)]
    max_size_gb: u64,
}

struct AppState {
    dir: PathBuf,
    tmp_dir: PathBuf,
    thumb_dir: PathBuf,
    max_size: u64,
    thumb_sem: Semaphore,
    counter: AtomicU64,
}

type Shared = Arc<AppState>;

fn die(msg: impl std::fmt::Display) -> ! {
    eprintln!("error: {msg}");
    std::process::exit(1);
}

#[tokio::main]
async fn main() {
    let args = Args::parse();

    let (owner, home) = detect_user_home().unwrap_or_else(|| {
        die("cannot work out your home folder; pass --dir /path/to/folder explicitly")
    });
    let wanted = args.dir.clone().unwrap_or_else(|| home.join("shared-folder"));

    if let Err(e) = fs::create_dir_all(&wanted).await {
        die(format!("cannot create/open shared folder {}: {e}", wanted.display()));
    }
    // Started with sudo? Make sure the real user owns the folder, not root.
    if std::env::var_os("SUDO_USER").is_some() {
        let _ = Command::new("chown").arg(format!("{owner}:")).arg(&wanted).status().await;
    }
    let dir = fs::canonicalize(&wanted)
        .await
        .unwrap_or_else(|e| die(format!("cannot resolve {}: {e}", wanted.display())));

    // Partial uploads live in a hidden folder on the same filesystem so the
    // final step is an atomic rename. Anything left there is from a crash.
    let tmp_dir = dir.join(".uploading");
    let _ = fs::remove_dir_all(&tmp_dir).await;
    if let Err(e) = fs::create_dir_all(&tmp_dir).await {
        die(format!("{} is not writable: {e}", dir.display()));
    }

    let thumb_dir = args.thumb_dir.unwrap_or_else(|| home.join(".cache/shared-storage-thumbs"));
    if let Err(e) = fs::create_dir_all(&thumb_dir).await {
        die(format!("cannot create thumbnail cache {}: {e}", thumb_dir.display()));
    }

    for tool in ["ffmpeg", "pdftoppm"] {
        if !tool_exists(tool).await {
            eprintln!(
                "warning: `{tool}` not found - {} thumbnails will be disabled (install it to enable them)",
                if tool == "ffmpeg" { "image/video" } else { "PDF" }
            );
        }
    }

    let state = Arc::new(AppState {
        dir: dir.clone(),
        tmp_dir,
        thumb_dir,
        max_size: args.max_size_gb.saturating_mul(1024 * 1024 * 1024),
        thumb_sem: Semaphore::new(4),
        counter: AtomicU64::new(0),
    });

    let app = Router::new()
        .route("/", get(index))
        .route("/api/info", get(info))
        .route("/api/files", get(list))
        .route("/api/upload", post(upload).layer(DefaultBodyLimit::disable()))
        .route("/thumb/{name}", get(thumb))
        .nest_service("/files", ServeDir::new(&dir))
        .layer(middleware::from_fn(file_guard))
        .with_state(state);

    let listener = tokio::net::TcpListener::bind(&args.bind)
        .await
        .unwrap_or_else(|e| die(format!("cannot bind {}: {e}", args.bind)));

    let port = listener.local_addr().map(|a| a.port()).unwrap_or(8080);
    println!("Serving {} (max {} GiB per file)", dir.display(), args.max_size_gb);
    println!("Listening on {}", args.bind);
    match lan_ip() {
        Some(ip) => println!("Open from any device on the network:  http://{ip}:{port}"),
        None => println!("Open from any device on the network:  http://<this-machine-ip>:{port}"),
    }

    if let Err(e) = axum::serve(listener, app).await {
        die(e);
    }
}

/// Find (username, home folder) of the person who should own the files:
/// the invoking user when run via sudo, otherwise the current user.
fn detect_user_home() -> Option<(String, PathBuf)> {
    let passwd = std::fs::read_to_string("/etc/passwd").unwrap_or_default();
    let lookup = |user: &str| -> Option<PathBuf> {
        passwd.lines().find_map(|l| {
            let f: Vec<&str> = l.split(':').collect();
            (f.len() >= 6 && f[0] == user && !f[5].is_empty()).then(|| PathBuf::from(f[5]))
        })
    };
    if let Ok(u) = std::env::var("SUDO_USER") {
        if let Some(h) = lookup(&u) {
            return Some((u, h));
        }
    }
    let user = std::env::var("USER").or_else(|_| std::env::var("LOGNAME")).unwrap_or_default();
    if let Some(h) = std::env::var_os("HOME").filter(|h| !h.is_empty()) {
        return Some((user, PathBuf::from(h)));
    }
    lookup(&user).map(|h| (user, h))
}

async fn tool_exists(tool: &str) -> bool {
    Command::new(tool)
        .arg("-version")
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(Stdio::null())
        .status()
        .await
        .is_ok()
}

/// Best-effort primary LAN address (a UDP "connect" sends no packets).
fn lan_ip() -> Option<std::net::IpAddr> {
    let s = std::net::UdpSocket::bind("0.0.0.0:0").ok()?;
    s.connect("8.8.8.8:80").ok()?;
    Some(s.local_addr().ok()?.ip())
}

// ---------------------------------------------------------------------------
// Pages & API
// ---------------------------------------------------------------------------

async fn index() -> impl IntoResponse {
    (
        [(header::CACHE_CONTROL, "no-cache")],
        Html(INDEX_HTML),
    )
}

#[derive(Serialize)]
struct Info {
    max_size: u64,
}

async fn info(State(st): State<Shared>) -> Json<Info> {
    Json(Info { max_size: st.max_size })
}

#[derive(Serialize)]
struct FileInfo {
    name: String,
    uploader: String,
    original: String,
    size: u64,
    mtime: u64,
    kind: &'static str,
}

fn kind_of(name: &str) -> &'static str {
    let ext = name
        .rsplit_once('.')
        .map(|(_, e)| e.to_ascii_lowercase())
        .unwrap_or_default();
    match ext.as_str() {
        "jpg" | "jpeg" | "jfif" | "png" | "gif" | "webp" | "bmp" | "avif" | "heic" | "heif"
        | "tif" | "tiff" | "svg" => "image",
        "mp4" | "mov" | "m4v" | "mkv" | "webm" | "avi" | "3gp" | "mpg" | "mpeg" | "wmv"
        | "flv" => "video",
        "mp3" | "wav" | "flac" | "m4a" | "aac" | "ogg" | "opus" | "wma" => "audio",
        "pdf" => "pdf",
        "zip" | "rar" | "7z" | "tar" | "gz" | "bz2" | "xz" => "archive",
        "doc" | "docx" | "odt" | "txt" | "md" | "rtf" => "doc",
        "xls" | "xlsx" | "csv" | "ods" => "sheet",
        "ppt" | "pptx" | "odp" => "slides",
        _ => "file",
    }
}

async fn list(State(st): State<Shared>) -> Result<Json<Vec<FileInfo>>, (StatusCode, String)> {
    let mut rd = fs::read_dir(&st.dir).await.map_err(io_err)?;
    let mut out = Vec::new();
    while let Some(entry) = rd.next_entry().await.map_err(io_err)? {
        let name = match entry.file_name().into_string() {
            Ok(n) => n,
            Err(_) => continue, // not valid UTF-8, cannot be addressed in a URL reliably
        };
        if name.starts_with('.') {
            continue;
        }
        // Follow symlinks so linked files show up too.
        let Ok(md) = fs::metadata(entry.path()).await else { continue };
        if !md.is_file() {
            continue;
        }
        let mtime = md
            .modified()
            .ok()
            .and_then(|t| t.duration_since(UNIX_EPOCH).ok())
            .map(|d| d.as_secs())
            .unwrap_or(0);
        let (uploader, original) = match name.split_once(" - ") {
            Some((u, o)) => (u.to_string(), o.to_string()),
            None => (String::new(), name.clone()),
        };
        out.push(FileInfo {
            kind: kind_of(&name),
            size: md.len(),
            mtime,
            uploader,
            original,
            name,
        });
    }
    out.sort_by(|a, b| b.mtime.cmp(&a.mtime).then_with(|| a.name.cmp(&b.name)));
    Ok(Json(out))
}

// ---------------------------------------------------------------------------
// Upload
// ---------------------------------------------------------------------------

#[derive(Deserialize)]
struct UploadQuery {
    /// Who is uploading (the name the visitor typed)
    name: String,
    /// Original file name on the visitor's device
    filename: String,
}

#[derive(Serialize)]
struct UploadResult {
    name: String,
    size: u64,
}

/// Deletes the temp file unless the upload was committed (covers client
/// disconnects, errors and size-limit aborts: the future is simply dropped).
struct TempGuard {
    path: PathBuf,
    armed: bool,
}
impl Drop for TempGuard {
    fn drop(&mut self) {
        if self.armed {
            let _ = std::fs::remove_file(&self.path);
        }
    }
}

fn io_err(e: io::Error) -> (StatusCode, String) {
    // ENOSPC
    if e.raw_os_error() == Some(28) {
        return (StatusCode::INSUFFICIENT_STORAGE, "Server disk is full".into());
    }
    eprintln!("io error: {e}");
    (StatusCode::INTERNAL_SERVER_ERROR, format!("Server error: {e}"))
}

fn truncate_bytes(s: &str, max: usize) -> String {
    if s.len() <= max {
        return s.to_string();
    }
    let mut end = max;
    while !s.is_char_boundary(end) {
        end -= 1;
    }
    s[..end].to_string()
}

/// Remove characters that could escape the folder or break the name format.
fn clean(s: &str) -> String {
    s.chars()
        .map(|c| if c.is_control() || c == '/' || c == '\\' { '_' } else { c })
        .collect::<String>()
        .trim()
        .to_string()
}

fn clean_uploader(s: &str) -> String {
    let mut u = clean(s);
    // " - " is the separator between uploader and file name.
    while u.contains(" - ") {
        u = u.replace(" - ", "-");
    }
    let u = u.trim_start_matches('.').trim().to_string();
    truncate_bytes(&u, 60).trim().to_string()
}

/// Create an empty placeholder file with a name nobody else has taken
/// ("create_new" is atomic), appending " (1)", " (2)"... on collisions.
async fn reserve_name(dir: &Path, prefix: &str, stem: &str, ext: &str) -> io::Result<(PathBuf, String)> {
    for n in 0..100_000u32 {
        let name = if n == 0 {
            format!("{prefix}{stem}{ext}")
        } else {
            format!("{prefix}{stem} ({n}){ext}")
        };
        let path = dir.join(&name);
        match fs::OpenOptions::new().write(true).create_new(true).open(&path).await {
            Ok(_) => return Ok((path, name)),
            Err(e) if e.kind() == io::ErrorKind::AlreadyExists => continue,
            Err(e) => return Err(e),
        }
    }
    Err(io::Error::new(io::ErrorKind::AlreadyExists, "too many files with the same name"))
}

async fn upload(
    State(st): State<Shared>,
    Query(q): Query<UploadQuery>,
    headers: HeaderMap,
    body: Body,
) -> Result<Json<UploadResult>, (StatusCode, String)> {
    let uploader = clean_uploader(&q.name);
    if uploader.is_empty() {
        return Err((StatusCode::BAD_REQUEST, "Please enter your name first".into()));
    }
    let mut original = clean(&q.filename);
    if original.is_empty() {
        original = "file".into();
    }

    let limit_msg = || {
        (
            StatusCode::PAYLOAD_TOO_LARGE,
            format!("File is larger than the {} GiB limit", st.max_size / (1024 * 1024 * 1024)),
        )
    };
    if let Some(len) = headers
        .get(header::CONTENT_LENGTH)
        .and_then(|v| v.to_str().ok())
        .and_then(|v| v.parse::<u64>().ok())
    {
        if len > st.max_size {
            return Err(limit_msg());
        }
    }

    // Split "name.ext" so a long name can be shortened without losing the extension.
    let (stem, ext) = match original.rsplit_once('.') {
        Some((s, e)) if !s.is_empty() && e.len() <= 16 => (s.to_string(), format!(".{e}")),
        _ => (original.clone(), String::new()),
    };
    let prefix = format!("{uploader} - ");
    let room = MAX_NAME_BYTES
        .saturating_sub(prefix.len() + ext.len() + 8) // 8 = room for " (1234)"
        .max(8);
    let stem = truncate_bytes(&stem, room);

    // 1) stream the raw body to a temp file
    let id = st.counter.fetch_add(1, Ordering::Relaxed);
    let nanos = std::time::SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|d| d.as_nanos())
        .unwrap_or(0);
    let tmp_path = st.tmp_dir.join(format!("{nanos:x}-{id}.part"));
    let mut guard = TempGuard { path: tmp_path.clone(), armed: true };

    let file = fs::File::create(&tmp_path).await.map_err(io_err)?;
    let mut writer = BufWriter::with_capacity(1 << 20, file);
    let mut written: u64 = 0;
    let mut stream = body.into_data_stream();
    while let Some(chunk) = stream.next().await {
        let chunk = chunk.map_err(|e| (StatusCode::BAD_REQUEST, format!("Upload interrupted: {e}")))?;
        written += chunk.len() as u64;
        if written > st.max_size {
            return Err(limit_msg());
        }
        writer.write_all(&chunk).await.map_err(io_err)?;
    }
    writer.flush().await.map_err(io_err)?;
    drop(writer);

    // 2) claim a unique final name and move the file into place (atomic rename)
    let (final_path, final_name) = reserve_name(&st.dir, &prefix, &stem, &ext).await.map_err(io_err)?;
    if let Err(e) = fs::rename(&tmp_path, &final_path).await {
        let _ = fs::remove_file(&final_path).await;
        return Err(io_err(e));
    }
    guard.armed = false;

    println!("uploaded: {final_name} ({written} bytes)");
    Ok(Json(UploadResult { name: final_name, size: written }))
}

// ---------------------------------------------------------------------------
// Serving files safely
// ---------------------------------------------------------------------------

fn pct_decode(s: &str) -> String {
    let b = s.as_bytes();
    let mut out = Vec::with_capacity(b.len());
    let mut i = 0;
    while i < b.len() {
        if b[i] == b'%' && i + 2 < b.len() {
            let h = (b[i + 1] as char).to_digit(16);
            let l = (b[i + 2] as char).to_digit(16);
            if let (Some(h), Some(l)) = (h, l) {
                out.push((h * 16 + l) as u8);
                i += 3;
                continue;
            }
        }
        out.push(b[i]);
        i += 1;
    }
    String::from_utf8_lossy(&out).into_owned()
}

/// Applies to everything under /files/:
///  * hides dot-files/folders (the temp upload area),
///  * `?dl=1` forces a download,
///  * anything a browser would execute (html, svg, js, xml) is always sent as
///    a download so an uploaded page can never run scripts on this origin,
///  * `nosniff` so the declared type is respected.
async fn file_guard(req: Request, next: Next) -> Response {
    let is_files = req.uri().path().starts_with("/files/");
    let mut force_download = false;
    if is_files {
        let decoded = pct_decode(req.uri().path());
        if decoded.contains('\0') || decoded.split('/').any(|seg| seg.starts_with('.')) {
            return StatusCode::NOT_FOUND.into_response();
        }
        force_download = req
            .uri()
            .query()
            .map(|q| q.split('&').any(|kv| kv == "dl=1"))
            .unwrap_or(false);
    }

    let mut resp = next.run(req).await;
    if is_files {
        let h = resp.headers_mut();
        h.insert(header::X_CONTENT_TYPE_OPTIONS, HeaderValue::from_static("nosniff"));
        let active = h
            .get(header::CONTENT_TYPE)
            .and_then(|v| v.to_str().ok())
            .map(|ct| {
                let ct = ct.to_ascii_lowercase();
                ct.starts_with("text/html")
                    || ct.contains("xml")
                    || ct.contains("javascript")
                    || ct.starts_with("image/svg")
            })
            .unwrap_or(false);
        if force_download || active {
            h.insert(header::CONTENT_DISPOSITION, HeaderValue::from_static("attachment"));
        }
    }
    resp
}

// ---------------------------------------------------------------------------
// Thumbnails (cached, generated on demand; originals are never modified)
// ---------------------------------------------------------------------------

fn safe_name(name: &str) -> bool {
    !name.is_empty()
        && name != "."
        && name != ".."
        && !name.starts_with('.')
        && !name.contains(['/', '\\', '\0'])
}

async fn thumb(State(st): State<Shared>, AxPath(name): AxPath<String>) -> Response {
    if !safe_name(&name) {
        return StatusCode::NOT_FOUND.into_response();
    }
    let kind = kind_of(&name);
    let lower = name.to_ascii_lowercase();
    if !matches!(kind, "image" | "video" | "pdf") || lower.ends_with(".svg") {
        return StatusCode::NOT_FOUND.into_response();
    }
    let src = st.dir.join(&name);
    let Ok(md) = fs::metadata(&src).await else {
        return StatusCode::NOT_FOUND.into_response();
    };
    if !md.is_file() {
        return StatusCode::NOT_FOUND.into_response();
    }

    let mtime = md
        .modified()
        .ok()
        .and_then(|t| t.duration_since(UNIX_EPOCH).ok())
        .map(|d| d.as_nanos())
        .unwrap_or(0);
    let mut hasher = DefaultHasher::new();
    (&name, md.len(), mtime).hash(&mut hasher);
    let key = format!("{:016x}", hasher.finish());
    let cached = st.thumb_dir.join(format!("{key}.jpg"));
    let marker = st.thumb_dir.join(format!("{key}.none"));

    if fs::try_exists(&marker).await.unwrap_or(false) {
        return StatusCode::NOT_FOUND.into_response();
    }
    if !fs::try_exists(&cached).await.unwrap_or(false) {
        // Limit parallel ffmpeg/pdftoppm processes.
        let _permit = st.thumb_sem.acquire().await.expect("semaphore closed");
        if !fs::try_exists(&cached).await.unwrap_or(false) {
            let ok = make_thumb(&src, &st.thumb_dir, &key, kind).await;
            if !ok {
                let _ = fs::write(&marker, b"").await; // don't retry on every page load
                return StatusCode::NOT_FOUND.into_response();
            }
        }
    }

    match fs::read(&cached).await {
        Ok(bytes) => (
            [
                (header::CONTENT_TYPE, "image/jpeg"),
                (header::CACHE_CONTROL, "public, max-age=86400"),
            ],
            bytes,
        )
            .into_response(),
        Err(_) => StatusCode::NOT_FOUND.into_response(),
    }
}

async fn run_tool(cmd: &mut Command) -> bool {
    let child = cmd
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(Stdio::null())
        .kill_on_drop(true)
        .spawn();
    let Ok(mut child) = child else { return false };
    match tokio::time::timeout(Duration::from_secs(60), child.wait()).await {
        Ok(Ok(status)) => status.success(),
        _ => {
            let _ = child.kill().await;
            false
        }
    }
}

async fn make_thumb(src: &Path, thumb_dir: &Path, key: &str, kind: &str) -> bool {
    let tmp_prefix = thumb_dir.join(format!("{key}.tmp"));
    let tmp_out = thumb_dir.join(format!("{key}.tmp.jpg"));
    let final_out = thumb_dir.join(format!("{key}.jpg"));
    let _ = fs::remove_file(&tmp_out).await;

    let ok = if kind == "pdf" {
        run_tool(
            Command::new("pdftoppm")
                .args(["-jpeg", "-singlefile", "-f", "1", "-l", "1", "-scale-to"])
                .arg(THUMB_SIZE.to_string())
                .arg(src)
                .arg(&tmp_prefix),
        )
        .await
    } else {
        let scale = format!(
            "scale={THUMB_SIZE}:{THUMB_SIZE}:force_original_aspect_ratio=decrease"
        );
        // Videos: try a frame 1s in (skips black intros); fall back to the first frame.
        let seeks: &[Option<&str>] = if kind == "video" { &[Some("1"), None] } else { &[None] };
        let mut done = false;
        for seek in seeks {
            let mut cmd = Command::new("ffmpeg");
            cmd.args(["-nostdin", "-hide_banner", "-loglevel", "error", "-y"]);
            if let Some(s) = seek {
                cmd.args(["-ss", s]);
            }
            cmd.arg("-i")
                .arg(src)
                .args(["-an", "-sn", "-frames:v", "1", "-vf", &scale, "-q:v", "5"])
                .arg(&tmp_out);
            if run_tool(&mut cmd).await
                && fs::metadata(&tmp_out).await.map(|m| m.len() > 0).unwrap_or(false)
            {
                done = true;
                break;
            }
        }
        done
    };

    if ok && fs::rename(&tmp_out, &final_out).await.is_ok() {
        true
    } else {
        let _ = fs::remove_file(&tmp_out).await;
        false
    }
}
