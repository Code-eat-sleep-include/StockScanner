# import requests
# import pandas as pd


# def get_nse_symbols():
#     """
#     Fetch all NSE equity symbols and return them
#     in Yahoo Finance format (e.g. RELIANCE.NS).
#     """

#     url = "https://archives.nseindia.com/content/equities/EQUITY_L.csv"

#     df = pd.read_csv(url)

#     symbols = (
#         df["SYMBOL"]
#         .dropna()
#         .astype(str)
#         .str.strip()
#         + ".NS"
#     )

#     return symbols.tolist()

# def get_bse_symbols():
#     """
#     Fetch all BSE equity symbols and return them
#     in Yahoo Finance format (e.g. 500325.BO).
#     """

#     url = "https://github.com/BennyThadikaran/BseIndiaApi/raw/master/data/ScripMaster.txt"

#     df = pd.read_csv(
#         url,
#         sep="|",
#         low_memory=False
#     )

#     symbols = (
#         df["Security Code"]
#         .dropna()
#         .astype(int)
#         .astype(str)
#         + ".BO"
#     )

#     return symbols.tolist()

import os

import pandas as pd

import requests

from datetime import datetime

from config import DATA_FOLDER

MASTER_URL = "https://images.dhan.co/api-data/api-scrip-master.csv"

MASTER_FILE = os.path.join(
    DATA_FOLDER,
    "instrument_master.csv"
)

def download_master():
    """
    Download the latest Dhan instrument master.
    """

    os.makedirs(DATA_FOLDER, exist_ok=True)

    response = requests.get(MASTER_URL, timeout=30)

    response.raise_for_status()

    with open(MASTER_FILE, "wb") as file:
        file.write(response.content)

def load_master():
    """
    Load the cached instrument master.
    Download it only once per day.
    """

    if not os.path.exists(MASTER_FILE):
        print("Downloading instrument master...")
        download_master()

    else:

        modified_date = datetime.fromtimestamp(
            os.path.getmtime(MASTER_FILE)
        ).date()

        today = datetime.now().date()

        if modified_date != today:
            print("Updating instrument master...")
            download_master()

    return pd.read_csv(MASTER_FILE)

def get_symbols(exchange):
    """
    Return Yahoo Finance symbols for NSE, BSE or ALL.
    """

    df = load_master()

    df = df[df["SEM_INSTRUMENT_NAME"] == "EQUITY"]

    if exchange == "NSE":

        df = df[df["SEM_EXM_EXCH_ID"] == "NSE"]

        symbols = df["SEM_TRADING_SYMBOL"] + ".NS"

    elif exchange == "BSE":

        df = df[df["SEM_EXM_EXCH_ID"] == "BSE"]

        symbols = df["SEM_SMST_SECURITY_ID"].astype(str) + ".BO"

    elif exchange == "ALL":

        nse = (
            df[df["SEM_EXM_EXCH_ID"] == "NSE"]["SEM_TRADING_SYMBOL"]
            + ".NS"
        )

        bse = (
            df[df["SEM_EXM_EXCH_ID"] == "BSE"]["SEM_SMST_SECURITY_ID"]
            .astype(str)
            + ".BO"
        )

        symbols = pd.concat([nse, bse])

    else:
        raise ValueError("Exchange must be NSE, BSE or ALL.")

    return sorted(symbols.unique().tolist())