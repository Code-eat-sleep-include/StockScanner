from modules.downloader import load_stock_data
from modules.aggregator import aggregate_candles
from modules.heikin_ashi import calculate_heikin_ashi
from modules.patterns import detect_doji


def scan_stock(symbol):
    """
    Scan a single stock and return the result.
    """

    df = load_stock_data(symbol)

    if df.empty:
        return None

    candles = aggregate_candles(df)

    if len(candles) < 2:
        return None

    ha = calculate_heikin_ashi(candles)

    last_candle = ha.iloc[-1]

    result = detect_doji(last_candle)

    return {
        "Symbol": symbol,
        "HA_Open": float(round(last_candle["HA_Open"], 2)),
        "HA_High": float(round(last_candle["HA_High"], 2)),
        "HA_Low": float(round(last_candle["HA_Low"], 2)),
        "HA_Close": float(round(last_candle["HA_Close"], 2)),
        "Body %": float(round(result["body_percent"] * 100, 2)),
        "Upper Wick %": float(round(result["upper_wick_percent"] * 100, 2)),
        "Lower Wick %": float(round(result["lower_wick_percent"] * 100, 2)),
        "Doji": bool(result["is_doji"])
    }