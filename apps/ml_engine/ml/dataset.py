NUMERIC_FEATURES = [

    "ema20",

    "ema50",

    "ema200",

    "rsi",

    "macd",

    "macd_signal",

    "atr",

    "bb_upper",

    "bb_middle",

    "bb_lower",

    "pattern_confidence",

]


BOOLEAN_FEATURES = [

    "bos",

    "choch",

    "liquidity_sweep",

    "fair_value_gap",

]


CATEGORICAL_FEATURES = [

    "pattern",

    "order_block",

    "market_trend",

    "trading_session",

    "volatility",

    "news_impact",

]


TARGET_COLUMN = "label"