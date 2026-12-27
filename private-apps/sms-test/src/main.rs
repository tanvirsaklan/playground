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
