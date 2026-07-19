from dataclasses import dataclass
from typing import Optional


@dataclass
class FeatureSnapshot:

    # ==========================================
    # INDICATORS
    # ==========================================

    ema20: Optional[float] = None

    ema50: Optional[float] = None

    ema200: Optional[float] = None

    rsi: Optional[float] = None

    macd: Optional[float] = None

    macd_signal: Optional[float] = None

    atr: Optional[float] = None

    bb_upper: Optional[float] = None

    bb_middle: Optional[float] = None

    bb_lower: Optional[float] = None

    # ==========================================
    # PRICE ACTION
    # ==========================================

    pattern: str = ""

    pattern_confidence: float = 0

    # ==========================================
    # SMART MONEY
    # ==========================================

    bos: bool = False

    choch: bool = False

    liquidity_sweep: bool = False

    fair_value_gap: bool = False

    order_block: str = ""

    # ==========================================
    # MARKET
    # ==========================================

    market_trend: str = ""

    trading_session: str = ""

    volatility: str = ""

    # ==========================================
    # NEWS
    # ==========================================

    news_impact: str = ""