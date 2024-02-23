import yfinance as yf
from datetime import datetime, timedelta
from pathlib import Path

# Define the instrument ticker symbol
ticker_symbol = "IWDA.AS"

print(f"Downloading data for {ticker_symbol}...")

# Create folder if it doesn't exist
folder_name = ticker_symbol.split('.')[0]  # Get the instrument name
Path(f"data/{folder_name}").mkdir(parents=True, exist_ok=True)

# Get today's date
current_date = datetime.now()
backlog_date = current_date - timedelta(days=0)

# Define the file path
file_path = f"data/{folder_name}/{backlog_date.strftime('%Y-%m-%d')}.csv"

if Path(file_path).exists():
    if Path(file_path).stat().st_size > 45:
        print(f"Data for {backlog_date.strftime('%Y-%m-%d')} already exists.")
        backlog_date += timedelta(days=1)

# Download historical data
data = yf.download(tickers=ticker_symbol, start=backlog_date, interval='1m')

# Save data to CSV file
data.to_csv(file_path)

print(f"Data downloaded for {backlog_date.strftime('%Y-%m-%d')} and saved to {file_path}")



