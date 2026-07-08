import pandas as pd


def calculate_heikin_ashi(df):
    """
    Calculate Heikin Ashi candles from OHLC data.
    """

    ha = df.copy()

    # HA Close
    ha["HA_Close"] = (
        ha["Open"] +
        ha["High"] +
        ha["Low"] +
        ha["Close"]
    ) / 4

    # HA Open
    ha["HA_Open"] = 0.0

    ha.iloc[0, ha.columns.get_loc("HA_Open")] = (
        ha.iloc[0]["Open"] +
        ha.iloc[0]["Close"]
    ) / 2

    for i in range(1, len(ha)):
        ha.iloc[i, ha.columns.get_loc("HA_Open")] = (
            ha.iloc[i - 1]["HA_Open"] +
            ha.iloc[i - 1]["HA_Close"]
        ) / 2

    # HA High
    ha["HA_High"] = ha[
        ["High", "HA_Open", "HA_Close"]
    ].max(axis=1)

    # HA Low
    ha["HA_Low"] = ha[
        ["Low", "HA_Open", "HA_Close"]
    ].min(axis=1)

    return ha