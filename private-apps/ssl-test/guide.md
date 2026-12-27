# SSLCommerz live payment test

A small project for `sslcommerz = 0.1.1`. `cargo run` creates a payment session, prints the payment link, then waits and shows what SSLCommerz sends back.

> **Live mode moves real money.** Start with 10.00 BDT, the gateway's minimum, and refund it from the merchant panel if needed.

## Before you start

- A recent stable Rust toolchain (built here with 1.91).
- **Live** store ID and store password. Sandbox credentials are separate and will not work on live.
- For the live validation and transaction query APIs, ask SSLCommerz to whitelist your public IP.
- If your live store is restricted to a registered domain, use that domain in `PUBLIC_URL`.

## 1. Create the project

```bash
cargo new sslc-test
cd sslc-test
```

```text
sslc-test/
├── .env          (yours, never committed)
├── .env.example
├── .gitignore
├── Cargo.toml
└── src/main.rs
```

## 2. `Cargo.toml`

```toml
[package]
name = "sslc-test"
version = "0.1.0"
edition = "2021"
publish = false

[dependencies]
sslcommerz = "=0.1.1"
tokio = { version = "1", features = ["full"] }
axum = "0.8"
dotenvy = "0.15"
```

## 3. `.env.example`

```bash
# LIVE credentials. Never commit the real .env file.
# Keep the single quotes: they stop characters like # and $ being misread.
SSLC_STORE_ID='your_live_store_id'
SSLC_STORE_PASSWORD='your_live_store_password'

# false = LIVE (real money), true = sandbox
SSLC_SANDBOX=false

# Custom payment. SSLCommerz accepts 10.00 to 500000.00 BDT.
AMOUNT=10.00
CUS_NAME='Test Customer'
CUS_EMAIL='test@example.com'
CUS_PHONE='01700000000'
PRODUCT_NAME='Test Product'

# Local callback server
PORT=3000
# Where SSLCommerz sends the customer back. Use a public tunnel URL to receive IPN.
PUBLIC_URL=https://math-baba.nutsutechnologies.com
```

## 4. `.gitignore`

```text
/target
.env
```

## 5. `src/main.rs`

```rust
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
```

## 6. Run

```bash
cp .env.example .env   # then put your live credentials in .env
cargo run
```

Expected shape of the output:

```text
Mode: LIVE (real money)
tran_id: TEST1798...
amount: 10.00 BDT

Session response:
{ ... "status": "SUCCESS", "GatewayPageURL": "https://..." ... }

Open this link to pay:

  https://...

Waiting for the callback on port 3000. Press Ctrl+C to stop.
```

Open the link and pay, fail or cancel. SSLCommerz then sends your browser, as a `POST`, to one of these:

- `https://math-baba.nutsutechnologies.com/success`
- `https://math-baba.nutsutechnologies.com/fail`
- `https://math-baba.nutsutechnologies.com/cancel`

The address bar shows whether you landed on the expected URL.

## 7. Seeing the returned data and IPN

What you see depends on where the domain points.

**The domain serves your existing site.** The local program receives nothing. You see whatever the site does with that `POST`, which may be a 404 or 405 page if it has no such route. To inspect the returned fields, open the browser's developer tools, turn on **Preserve log** in the Network tab before paying, and check the payload of the `/success` request.

**The domain forwards to this program.** The returned fields, signature check, validation result and transaction query appear in the terminal and browser. Either:

- run the program on the domain's server and have its reverse proxy forward `/success`, `/fail`, `/cancel` and `/ipn` to `127.0.0.1:3000`, or
- run it on your machine behind a tunnel mapped to the domain.

The program also sends `https://math-baba.nutsutechnologies.com/ipn` as `ipn_url`. You may need to set the same IPN URL in the merchant panel. For the validation and query APIs, the IP to whitelist is that of the machine running this program.

While these routes forward to the program, anyone can post to them and see the transaction query result, so remove the forwarding when you finish.

## Troubleshooting

| What you see | What to check |
|---|---|
| `Could not load .env` | Run from the project root and make sure `.env` exists. |
| `Session not created` | Read `failedreason`. Common causes are wrong or sandbox credentials, an inactive store, or an amount out of range. |
| `error sending request` | Network, DNS, firewall or TLS problem. Read the `caused by` lines. |
| `error decoding response body` | The gateway returned something that is not JSON. The crate discards the raw body, so repeat the request with `curl` to see it. |
| `Signature valid: false` | The store password does not match, or the posted data was changed. |
| Validation or query is refused | Check that your public IP is whitelisted. |
| No callback arrives | Check that the domain forwards to `PORT` and the program is still running. |

A redirect to `/success` alone does not prove payment. Trust the order only when the output says `PAYMENT VERIFIED`.
