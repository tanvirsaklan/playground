# shared-storage-server

LAN file drop with a Google-Drive-style browser UI. One Rust binary, no database.

* Open `http://<machine-ip>:8080` from any phone/laptop on the network.
* Each visitor enters a name once (remembered in the browser).
* Uploads are streamed raw to disk (no re-encoding, no modification) and saved as
  `<Name> - <original filename>`; duplicates become `... (1)`, `... (2)`.
* Up to 200 files per upload, up to 5 GiB each (`--max-size-gb`), 3 transferred in parallel,
  with per-file progress and automatic retry on network blips.
* Browse as grid/list with thumbnails (images, videos, PDFs), search, filter by person,
  sort, full-screen preview (arrow keys to flip), download, Range support so videos seek.
* View / download / upload only: nothing can be deleted or renamed from the browser.

## Build & run

    sudo apt install ffmpeg poppler-utils      # thumbnails (optional but recommended)
    cargo build --release
    ./target/release/shared-storage-server     # defaults: 0.0.0.0:8080, ~/shared-folder (created automatically)

Options: `--bind 0.0.0.0:8080  --dir ~/shared-folder  --thumb-dir ~/.cache/shared-storage-thumbs  --max-size-gb 5`

If a firewall is on: `sudo ufw allow 8080/tcp`.

## Run at boot (systemd)

    sudo cp target/release/shared-storage-server /usr/local/bin/
    sudo cp shared-storage.service /etc/systemd/system/   # edit User= first
    sudo systemctl enable --now shared-storage

## Notes

* No authentication: anyone who can reach the port can upload and download. Keep it on a trusted LAN.
* Files that browsers would execute (.html, .svg, .js, .xml) are always served as downloads.
* HEIC photos upload fine; thumbnails need an ffmpeg built with HEIF support, otherwise a badge is shown.
* Thumbnails are cached outside the shared folder; deleting the cache is always safe.
