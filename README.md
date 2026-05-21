# Crypto Price Tracker

Python-based cryptocurrency tracking tool that retrieves live market data, normalizes results, and exports structured reports.

## Features

- Live cryptocurrency price retrieval
- Configurable tracked assets
- API-driven data collection
- 24-hour change tracking
- Data normalization
- CSV export support
- Error handling and validation

## Workflow

```text
Build Request Parameters
        ↓
Fetch API Data
        ↓
Validate Response
        ↓
Normalize Results
        ↓
Generate Structured Rows
        ↓
Export CSV Report
```

## Example Configuration

```python
COIN_IDS = [
    "bitcoin",
    "ethereum",
    "solana",
    "dogecoin",
    "cardano"
]

TARGET_CURRENCY = "usd"
REQUEST_TIMEOUT = 10
```

## Example Output

```text
Live Crypto Prices

Bitcoin: $109,245.23 | 24h Change: 2.18%
Ethereum: $2,634.84 | 24h Change: -1.12%
Solana: $174.72 | 24h Change: 4.27%
Dogecoin: $0.23 | 24h Change: 0.84%
Cardano: $0.81 | 24h Change: -2.11%

Saved 5 coins to crypto_prices.csv
```

## Status

Functional implementation / active development
