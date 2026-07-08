import pandas as pd
from config import TIMEFRAME

def aggregate_candles(df, timeframe=TIMEFRAME):
    """
    Convert daily OHLCV data into completed 6-month OHLCV candles.
    """

    aggregated = df.resample(timeframe).agg({
        "Open": "first",
        "High": "max",
        "Low": "min",
        "Close": "last",
        "Adj Close": "last",
        "Volume": "sum"
    })

    aggregated.dropna(inplace=True)

    # Remove the currently forming 6-month candle
    today = pd.Timestamp.today()

    current_period = pd.Timestamp(
        year=today.year,
        month=1 if today.month <= 6 else 7,
        day=1
    )

    if len(aggregated) > 0 and aggregated.index[-1] == current_period:
        aggregated = aggregated.iloc[:-1]

    return aggregated