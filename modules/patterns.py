from config import BODY_THRESHOLD, WICK_THRESHOLD

def detect_doji(candle, body_threshold=BODY_THRESHOLD, wick_threshold=WICK_THRESHOLD):
    """
    Detect whether a Heikin Ashi candle is a Doji.

    body_threshold = maximum body as % of total range
    wick_threshold = minimum wick as % of total range
    """

    body = abs(candle["HA_Close"] - candle["HA_Open"])

    candle_range = candle["HA_High"] - candle["HA_Low"]

    # Avoid division by zero
    if candle_range == 0:
        return {
            "is_doji": False,
            "body_percent": 0,
            "upper_wick_percent": 0,
            "lower_wick_percent": 0
        }

    upper_wick = (
        candle["HA_High"]
        - max(candle["HA_Open"], candle["HA_Close"])
    )

    lower_wick = (
        min(candle["HA_Open"], candle["HA_Close"])
        - candle["HA_Low"]
    )

    body_percent = body / candle_range
    upper_percent = upper_wick / candle_range
    lower_percent = lower_wick / candle_range

    is_doji = (
        body_percent <= body_threshold
        and upper_percent >= wick_threshold
        and lower_percent >= wick_threshold
    )

    return {
        "is_doji": is_doji,
        "body_percent": body_percent,
        "upper_wick_percent": upper_percent,
        "lower_wick_percent": lower_percent
    }