import os
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from threading import Lock

import time

from config import (
    MAX_DOWNLOAD_RETRIES,
    RETRY_DELAY
)

DATA_FOLDER = "data"
file_lock = Lock()

def download_stock(symbol, period="15y", interval="1d"):
    """
    Download historical data with automatic retries.
    """

    for attempt in range(MAX_DOWNLOAD_RETRIES):

        try:

            df = yf.download(
                symbol,
                period=period,
                interval=interval,
                auto_adjust=False,
                progress=False
            )

            if df.columns.nlevels > 1:
                df.columns = df.columns.get_level_values(0)

            if not df.empty:
                return df

        except Exception:

            pass

        if attempt < MAX_DOWNLOAD_RETRIES - 1:
            time.sleep(RETRY_DELAY)

    return pd.DataFrame()

def update_stock_data(df, symbol):
    """
    Download only the missing daily data and append it to the cached DataFrame.
    """

    last_date = df.index[-1].date()

    today = datetime.now().date()

    # Cache is already up-to-date (or ahead)
    if last_date >= today:
        return df

    start_date = last_date + timedelta(days=1)

    new_data = pd.DataFrame()

    for attempt in range(MAX_DOWNLOAD_RETRIES):

        try:

            new_data = yf.download(
                symbol,
                start=start_date.strftime("%Y-%m-%d"),
                interval="1d",
                auto_adjust=False,
                progress=False
            )

            if new_data.columns.nlevels > 1:
                new_data.columns = new_data.columns.get_level_values(0)

            if not new_data.empty:
                break

        except Exception:
            pass

        if attempt < MAX_DOWNLOAD_RETRIES - 1:
            time.sleep(RETRY_DELAY)

    if new_data.empty:
        return df

    updated_df = pd.concat([df, new_data])

    updated_df = updated_df[~updated_df.index.duplicated(keep="last")]

    return updated_df

def save_stock_data(df, symbol):
    os.makedirs(DATA_FOLDER, exist_ok=True)

    filename = symbol.replace(".", "_") + ".csv"
    filepath = os.path.join(DATA_FOLDER, filename)

    temp_filepath = filepath + ".tmp"

    df.to_csv(temp_filepath, index_label="Date")

    os.replace(temp_filepath, filepath)

    return filepath

def cache_is_updated_today(filepath):
    """
    Returns True if the cache file was modified today.
    """

    if not os.path.exists(filepath):
        return False

    modified_time = datetime.fromtimestamp(
        os.path.getmtime(filepath)
    )

    today = datetime.now()

    return modified_time.date() == today.date()

def load_stock_data(symbol):
    filename = symbol.replace(".", "_") + ".csv"
    filepath = os.path.join(DATA_FOLDER, filename)

    if os.path.exists(filepath):

        df = pd.read_csv(
            filepath,
            index_col="Date",
            parse_dates=True
        )

        if cache_is_updated_today(filepath):
            return df

        updated_df = update_stock_data(df, symbol)

        if updated_df.empty:
            return df
        
        with file_lock:

            temp_filepath = filepath + ".tmp"

            updated_df.to_csv(temp_filepath, index_label="Date")

            os.replace(temp_filepath, filepath)

        return updated_df

    df = download_stock(symbol)

    with file_lock:
        save_stock_data(df, symbol)

    return df