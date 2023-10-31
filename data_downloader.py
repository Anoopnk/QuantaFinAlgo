import ccxt
import datetime
import os
import pandas as pd
from pathlib import Path
from argparse import ArgumentParser
from tqdm import tqdm


# Function to fetch and save data to a CSV file
def fetch_and_save_data(exchange, symbol, timeframe, start_date, end_date):
    if start_date < end_date:
        back_date = start_date
        forward_date = end_date
    else:
        back_date = end_date
        forward_date = start_date
    downloading_date = back_date

    # Create the directory if it does not exist
    Path(f"data/{symbol.replace('/', '_')}").mkdir(parents=True, exist_ok=True)

    with tqdm(total=(forward_date - back_date).days) as pbar:
        pbar.set_description(f"Downloading {symbol} {timeframe} data")

        while downloading_date <= forward_date:
            pbar.update((downloading_date - back_date).days)

            # Define the file name with the date
            filename = f"data/{symbol.replace('/', '_')}/{symbol.replace('/', '_')}_{timeframe}_{downloading_date.strftime('%Y-%m-%d')}.csv"

            # Check if the file exists, if so, skip
            if os.path.exists(filename):
                # print(f"File {filename} already exists. Skipping.")
                downloading_date += datetime.timedelta(days=1)
                continue

            # Convert dates to Unix timestamps (in milliseconds)
            since = int(downloading_date.timestamp() * 1000)
            next_day = downloading_date + datetime.timedelta(days=1)
            until = int(next_day.timestamp() * 1000)

            # Request historical data
            historical_data = exchange.fetch_ohlcv(symbol, timeframe, since, limit=None, params={'endTime': until})

            # Create a DataFrame
            df = pd.DataFrame(historical_data, columns=['Timestamp', 'Open', 'High', 'Low', 'Close', 'Volume'])

            # Save to CSV
            df.to_csv(filename, index=False)

            downloading_date += datetime.timedelta(days=1)


# Parse the arguments
parser = ArgumentParser()
parser.add_argument("--symbol", help="Symbol to fetch data for", default="BTC/USDT")
parser.add_argument("--timeframe", help="Timeframe to fetch data for", default="1m")
parser.add_argument("--period", help="Period to fetch data for (in days)", default=365, type=int)
args = parser.parse_args()

# Get today's and one year ago date
end_date = datetime.datetime.now().date()

start_date = end_date - datetime.timedelta(days=args.period)

if "__main__" == __name__:
    # Set up the exchange. Need to add API key later for trading
    exchange = ccxt.binance({
        'enableRateLimit': True,  # Honor the rate limit from the exchange,
        'countries': ["EU"],
        'timeframes': {
            '1m': '1minute',
            '1h': '1hour',
            '1d': '1day',
            '1M': '1month',
            '1y': '1year'
        },
        'timeout': 1000
    })

    try:
        fetch_and_save_data(exchange, args.symbol, args.timeframe, start_date, end_date)
    except KeyboardInterrupt:
        print("Gracefully stopping the download!")
    except Exception as e:
        print("Error occurred while fetching data")
        print(e)
