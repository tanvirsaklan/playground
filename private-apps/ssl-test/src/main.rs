use axum::{
    extract::{Form, State},
    http::Uri,
    routing::post,
    Router,
};
use sslcommerz::{SSLCommerz, SSLError};
use std::{
    collections::{BTreeMap, HashMap},
    env,
    error::Error,
    sync::Arc,
    time::{SystemTime, UNIX_EPOCH},
};

struct App {
    ssl: SSLCommerz,
    tran_id: String,
    amount: String,
}

fn var_or(key: &str, default: &str) -> String {
    env::var(key).unwrap_or_else(|_| default.to_string())
}

fn required(key: &str) -> Result<String, String> {
    env::var(key)
        .ok()
        .filter(|v| !v.trim().is_empty())
        .ok_or_else(|| format!("{key} is missing. Add it to .env"))
}

/// Formats an error with its causes. The URL is removed because
/// GET requests carry the store password in the query string.
fn describe(err: SSLError) -> String {
    match err {
        SSLError::Http(e) => {
            let e = e.without_url();
            let mut text = e.to_string();
            let mut cause = e.source();
            while let Some(c) = cause {
                text.push_str(&format!("\n  caused by: {c}"));
                cause = c.source();
            }
            text
        }
        other => other.to_string(),
    }
}

#[tokio::main]
async fn main() {
    if let Err(e) = run().await {
        eprintln!("Error: {e}");
        std::process::exit(1);
    }
}

async fn run() -> Result<(), Box<dyn Error>> {
    dotenvy::dotenv().map_err(|e| format!("Could not load .env: {e}"))?;

    let store_id = required("SSLC_STORE_ID")?;
    let store_pass = required("SSLC_STORE_PASSWORD")?;
    let sandbox = match var_or("SSLC_SANDBOX", "false").as_str() {
        "true" => true,
        "false" => false,
        other => return Err(format!("SSLC_SANDBOX must be true or false, got {other}").into()),
    };
    let amount = var_or("AMOUNT", "10.00");
    let port: u16 = var_or("PORT", "3000").parse()?;
    let public_url = var_or("PUBLIC_URL", &format!("http://localhost:{port}"));
    let public_url = public_url.trim_end_matches('/');

    // Bind before creating the session, so a busy port fails early.
    let listener = tokio::net::TcpListener::bind(("127.0.0.1", port)).await?;

    let tran_id = format!("TEST{}", SystemTime::now().duration_since(UNIX_EPOCH)?.as_millis());

    let fields = [
        ("total_amount", amount.clone()),
        ("currency", "BDT".into()),
        ("tran_id", tran_id.clone()),
        ("success_url", format!("{public_url}/success")),
        ("fail_url", format!("{public_url}/fail")),
        ("cancel_url", format!("{public_url}/cancel")),
        ("emi_option", "0".into()),
        ("cus_name", var_or("CUS_NAME", "Test Customer")),
        ("cus_email", var_or("CUS_EMAIL", "test@example.com")),
        ("cus_phone", var_or("CUS_PHONE", "01700000000")),
        ("cus_add1", "Test address".into()),
        ("cus_city", "Dhaka".into()),
        ("cus_country", "Bangladesh".into()),
        ("shipping_method", "NO".into()),
        ("num_of_item", "1".into()),
        ("product_name", var_or("PRODUCT_NAME", "Test Product")),
        ("product_category", "Test".into()),
        ("product_profile", "general".into()),
    ];
    let mut payload: HashMap<String, String> =
        fields.into_iter().map(|(k, v)| (k.to_string(), v)).collect();

    // IPN is a server-to-server call, so it cannot reach localhost.
    if !public_url.contains("localhost") && !public_url.contains("127.0.0.1") {
        payload.insert("ipn_url".into(), format!("{public_url}/ipn"));
    }

    let mode = if sandbox { "SANDBOX" } else { "LIVE (real money)" };
    println!("Mode: {mode}\ntran_id: {tran_id}\namount: {amount} BDT\n");

    let ssl = SSLCommerz::new(&store_id, &store_pass, sandbox);
    let response = ssl.create_session(payload).await.map_err(describe)?;
    println!("Session response:\n{response:#}\n");

    // A rejected session is still Ok(..), and GatewayPageURL may be "".
    let status = response["status"].as_str().unwrap_or("");
    let url = response["GatewayPageURL"].as_str().unwrap_or("");
    if status != "SUCCESS" || url.is_empty() {
        let reason = response["failedreason"].as_str().unwrap_or("no reason given");
        return Err(format!("Session not created (status={status:?}): {reason}").into());
    }

    println!("Open this link to pay:\n\n  {url}\n");
    println!("Waiting for the callback on port {port}. Press Ctrl+C to stop.");

    let state = Arc::new(App { ssl, tran_id, amount });
    let router = Router::new()
        .route("/success", post(callback))
        .route("/fail", post(callback))
        .route("/cancel", post(callback))
        .route("/ipn", post(callback))
        .with_state(state);

    axum::serve(listener, router).await?;
    Ok(())
}

async fn callback(
    State(app): State<Arc<App>>,
    uri: Uri,
    Form(body): Form<HashMap<String, String>>,
) -> String {
    let mut out = format!("=== POST {} ===\n", uri.path());

    for (k, v) in body.iter().collect::<BTreeMap<_, _>>() {
        out.push_str(&format!("{k} = {v}\n"));
    }

    let hash_ok = app.ssl.hash_validate_ipn(&body);
    out.push_str(&format!("\nSignature valid: {hash_ok}\n"));

    if let Some(val_id) = body.get("val_id").filter(|v| !v.is_empty()) {
        match app.ssl.validation_transaction_order(val_id).await {
            Ok(res) => {
                out.push_str(&format!("\nValidation API:\n{res:#}\n"));

                let status_ok = matches!(res["status"].as_str(), Some("VALID" | "VALIDATED"));
                let tran_ok = res["tran_id"].as_str() == Some(app.tran_id.as_str());
                let paid = res["amount"].as_str().and_then(|a| a.parse::<f64>().ok());
                let expected = app.amount.parse::<f64>().ok();
                let amount_ok = matches!((paid, expected), (Some(p), Some(e)) if (p - e).abs() < 0.01);

                let verdict = if hash_ok && status_ok && tran_ok && amount_ok {
                    "PAYMENT VERIFIED"
                } else {
                    "NOT VERIFIED"
                };
                out.push_str(&format!(
                    "\n{verdict} (signature={hash_ok}, status={status_ok}, tran_id={tran_ok}, amount={amount_ok})\n"
                ));
            }
            Err(e) => out.push_str(&format!("\nValidation API error: {}\n", describe(e))),
        }
    }

    match app.ssl.transaction_query_tranid(&app.tran_id).await {
        Ok(res) => out.push_str(&format!("\nTransaction query:\n{res:#}\n")),
        Err(e) => out.push_str(&format!("\nTransaction query error: {}\n", describe(e))),
    }

    println!("\n{out}");
    out
}
