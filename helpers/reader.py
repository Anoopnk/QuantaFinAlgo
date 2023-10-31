import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path
import os
import warnings

# Data directory resolved relative to the repository root (this file lives in helpers/)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def read_historic(symbol, start_date=datetime.now().date(), period=None, timeframe="1m") -> pd.DataFrame:
    """
    Read historic data from a CSV file for the given symbol and timeframe.
    :param symbol:
    :param start_date:
    :param period:
    :param timeframe:
    :return:
    """
    end_date = start_date + timedelta(days=period or 0)
    df = pd.DataFrame()
    while start_date <= end_date:
        symbol_dir = symbol.replace('/', '_')
        filename = str(DATA_DIR / symbol_dir / f"{symbol_dir}_{timeframe}_{start_date.strftime('%Y-%m-%d')}.csv")
        if not os.path.exists(filename):
            warnings.warn(f"File {filename} does not exist. Skipping.")
            start_date += timedelta(days=1)
            continue

        df = pd.concat([df, pd.read_csv(filename)])
        start_date += timedelta(days=1)

    # Set the index to the Timestamp column
    df.set_index('Timestamp', inplace=True)

    # Convert the index to datetime
    df.index = pd.to_datetime(df.index, unit='ms')

    # Rename the Volume column to Volume_(symbol)
    df.rename(columns={'Volume': f'{symbol}'}, inplace=True)

    return df
