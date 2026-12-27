# rustmimsms SMS test

A small project for `rustmimsms = 0.1.0`. `cargo run` sends a test SMS using the credentials in `.env`.

> Messages are real and use your SMS balance. Test with your own number first.

## Before you start

- A recent stable Rust toolchain (built here with 1.91).
- A MiMSMS account with API key, username, an approved sender ID and some balance.
- If your account restricts API access by IP, whitelist your public IP.

## 1. Create the project

```bash
cargo new sms-test
cd sms-test
```

## 2. `Cargo.toml`

```toml
[package]
name = "sms-test"
version = "0.1.0"
edition = "2021"
publish = false

[dependencies]
rustmimsms = "=0.1.0"
tokio = { version = "1", features = ["full"] }
dotenvy = "0.15"
```

## 3. `.env.example`

```bash
# MiMSMS credentials. Never commit the real .env file.
MIM_SMS_API_KEY='your_api_key'
MIM_SMS_USER='your_username'
MIM_SMS_SENDER_ID='your_sender_id'

# One number sends a single SMS. Several (comma-separated) use bulk send.
TEST_NUMBERS=01XXXXXXXXX
TEST_MESSAGE='Test SMS from rustmimsms'
```

## 4. `.gitignore`

```text
/target
.env
```

## 5. `src/main.rs`

```rust
use rustmimsms::{formatted_phone_number, send_bulk_sms, send_sms};
use std::{env, error::Error};

#[tokio::main]
async fn main() {
    if let Err(e) = run().await {
        eprintln!("Error: {e}");
        let mut cause = e.source();
        while let Some(c) = cause {
            eprintln!("  caused by: {c}");
            cause = c.source();
        }
        std::process::exit(1);
    }
}

fn required(key: &str) -> Result<String, String> {
    env::var(key)
        .ok()
        .filter(|v| !v.trim().is_empty())
        .ok_or_else(|| format!("{key} is missing. Add it to .env"))
}

async fn run() -> Result<(), Box<dyn Error>> {
    dotenvy::dotenv().map_err(|e| format!("Could not load .env: {e}"))?;

    // The crate reads these itself. Checking here gives a clearer error.
    for key in ["MIM_SMS_API_KEY", "MIM_SMS_USER", "MIM_SMS_SENDER_ID"] {
        required(key)?;
    }
    let raw = required("TEST_NUMBERS")?;
    let message = required("TEST_MESSAGE")?;

    let numbers: Vec<&str> = raw.split(',').map(str::trim).filter(|n| !n.is_empty()).collect();
    if numbers.is_empty() {
        return Err("TEST_NUMBERS has no numbers".into());
    }

    // Catch bad numbers before spending SMS balance.
    for n in &numbers {
        let formatted = formatted_phone_number(n);
        let valid = formatted.len() == 13
            && formatted.starts_with("8801")
            && formatted.chars().all(|c| c.is_ascii_digit());
        if !valid {
            return Err(format!("Invalid Bangladeshi mobile number: {n}").into());
        }
        println!("Recipient: {n} -> {formatted}");
    }
    println!("Message:   {message}\n");

    let result = match numbers.as_slice() {
        [one] => send_sms(one, &message).await?,
        _ => send_bulk_sms(numbers, &message).await?,
    };

    println!("Accepted by gateway: {result}");
    Ok(())
}
```

## 6. Run

```bash
cp .env.example .env   # then fill in your credentials and number
cargo run
```

Expected shape of a successful run:

```text
Recipient: 01XXXXXXXXX -> 8801XXXXXXXXX
Message:   Test SMS from rustmimsms

Accepted by gateway: <result from MiMSMS>
```

"Accepted" does not guarantee delivery. Check the phone and the delivery report in the MiMSMS panel.

## Troubleshooting

| What you see | What to check |
|---|---|
| `Could not load .env` | Run from the project root and make sure `.env` exists. |
| `Invalid Bangladeshi mobile number` | Use a form such as `01XXXXXXXXX` or `8801XXXXXXXXX`. |
| `SMS Failed: ...` or `Bulk SMS Failed: ...` | The gateway rejected the request. Check credentials, sender ID, balance and IP restrictions. |
| `error sending request` | Network, DNS, firewall or TLS problem. Read the `caused by` lines. |
| `error decoding response body` | The reply did not match the JSON the crate expects. The raw body is lost, so repeat the request with `curl` to see it. |
