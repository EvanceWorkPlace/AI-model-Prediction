from dataclasses import dataclass

@dataclass
class MarketContext:
    pair: object
    timeframe: str
    candles: list
    current_index: int
    indicators: dict = None
    patterns: list = None
    smart_money: dict = None
    decision: dict = None