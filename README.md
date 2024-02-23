# QuantaFinAlgo

A small set of market-data utilities for quantitative finance experiments. It bundles
downloaders that fetch historical price data and a helper for reading that data back
into pandas:

- **`data_downloader.py`** — fetches OHLCV crypto candles from Binance via
  [CCXT](https://github.com/ccxt/ccxt), one CSV file per day.
- **`IWDA_downloader.py`** — fetches data for the IWDA ETF (`IWDA.AS`) via
  [yfinance](https://github.com/ranaroussi/yfinance).
- **`helpers/reader.py`** — a CSV reader that stitches the per-day files back into a
  single pandas `DataFrame` for a given symbol, timeframe, and date range.

> **Market data is not bundled with this repository.** The `data/` directory is
> git-ignored. You populate it yourself by running the downloaders below.

## Requirements

- Python 3.11+
- Dependencies pinned in `requirements.txt`:
  - `pandas`
  - `ccxt`
  - `tqdm`
  - `yfinance`

## Install

```bash
# (optional) create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

### 1. Download crypto OHLCV data — `data_downloader.py`

Fetches OHLCV candles from Binance and writes one CSV per day into
`data/<SYMBOL>/<SYMBOL>_<timeframe>_<YYYY-MM-DD>.csv`. Days that are already on disk
are skipped, so re-running is incremental.

```bash
# Defaults: BTC/USDT, 1m candles, last 365 days
python data_downloader.py

# Custom symbol / timeframe / period (in days)
python data_downloader.py --symbol ETH/USDT --timeframe 1m --period 90
```

Arguments:

| Flag          | Default     | Description                               |
| ------------- | ----------- | ----------------------------------------- |
| `--symbol`    | `BTC/USDT`  | Trading pair to fetch.                    |
| `--timeframe` | `1m`        | Candle timeframe (e.g. `1m`, `1h`, `1d`). |
| `--period`    | `365`       | How many days back to fetch.              |

> No API key is required to download public market data. The commented-out API-key
> setup in the exchange config is a placeholder for future trading features and is not
> needed for downloads.

### 2. Download IWDA ETF data — `IWDA_downloader.py`

Fetches 1-minute data for the IWDA ETF (`IWDA.AS`) via yfinance and saves it under
`data/IWDA/`.

```bash
python IWDA_downloader.py
```

### 3. Read data back — `helpers/reader.py`

`read_historic` loads the per-day CSVs for a symbol/timeframe into a single pandas
`DataFrame`, indexed by timestamp. The data directory is resolved relative to the
repository root, so it works regardless of where you check the repo out.

```python
from datetime import date
from helpers.reader import read_historic

# Read 7 days of BTC/USDT 1-minute data starting from a given date
df = read_historic("BTC/USDT", start_date=date(2023, 10, 30), period=7, timeframe="1m")
print(df.head())
```

Parameters:

- `symbol` — e.g. `"BTC/USDT"` (the `/` is mapped to `_` for directory/file names).
- `start_date` — a `datetime.date`; defaults to today.
- `period` — number of days to read forward from `start_date`.
- `timeframe` — candle timeframe matching the downloaded files (default `"1m"`).

Missing daily files are skipped with a warning, so partial date ranges still load.

## License

[MIT](LICENSE)
