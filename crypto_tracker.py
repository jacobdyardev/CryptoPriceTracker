from __future__ import annotations

import csv
from pathlib import Path

import requests


# Store the default coins and target currency near the top.
COIN_IDS = ["bitcoin", "ethereum", "solana", "dogecoin", "cardano"]
TARGET_CURRENCY = "usd"
OUTPUT_FILE = Path("crypto_prices.csv")
API_URL = "https://api.coingecko.com/api/v3/simple/price"
REQUEST_TIMEOUT = 10


# Build the query parameters for the CoinGecko request.
def build_params() -> dict[str, str]:
    return {
        "ids": ",".join(COIN_IDS),
        "vs_currencies": TARGET_CURRENCY,
        "include_24hr_change": "true",
    }


# Fetch the latest crypto prices from CoinGecko.
def fetch_crypto_prices(params: dict[str, str]) -> dict:
    response = requests.get(API_URL, params=params, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()


# Turn the API response into clean rows for printing and CSV output.
def format_crypto_rows(price_data: dict) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    for coin_id in COIN_IDS:
        coin_data = price_data.get(coin_id)
        if not coin_data:
            continue

        price = coin_data.get(TARGET_CURRENCY)
        change_24h = coin_data.get(f"{TARGET_CURRENCY}_24h_change")

        if price is None or change_24h is None:
            continue

        rows.append(
            {
                "Coin": coin_id.title(),
                "Price USD": f"{price:,.2f}",
                "24h Change %": f"{change_24h:.2f}%",
            }
        )

    return rows


# Save the formatted rows into a CSV file.
def save_to_csv(rows: list[dict[str, str]], output_path: Path) -> None:
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=["Coin", "Price USD", "24h Change %"],
        )
        writer.writeheader()
        writer.writerows(rows)


# Run the tracker from start to finish.
def main() -> None:
    params = build_params()

    try:
        price_data = fetch_crypto_prices(params)
    except requests.RequestException as error:
        print(f"Error fetching crypto prices: {error}")
        return

    if not price_data:
        print("No crypto price data was returned.")
        return

    rows = format_crypto_rows(price_data)
    if not rows:
        print("No usable crypto price data was found.")
        return

    print("Live Crypto Prices\n")
    for row in rows:
        print(
            f"{row['Coin']}: ${row['Price USD']} | 24h Change: {row['24h Change %']}"
        )

    save_to_csv(rows, OUTPUT_FILE)
    print(f"\nSaved {len(rows)} coins to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
