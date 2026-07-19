from .feature_snapshot import (
    FeatureSnapshot
)


class SnapshotBuilder:

    def build(
        self,
        indicators,
        patterns,
        smart_money,
        market_context
    ):

        snapshot = FeatureSnapshot()

        # ==========================================
        # INDICATORS
        # ==========================================

        snapshot.ema20 = indicators.get(
            "ema20"
        )

        snapshot.ema50 = indicators.get(
            "ema50"
        )

        snapshot.ema200 = indicators.get(
            "ema200"
        )

        snapshot.rsi = indicators.get(
            "rsi"
        )

        snapshot.macd = indicators.get(
            "macd"
        )

        snapshot.macd_signal = indicators.get(
            "macd_signal"
        )

        snapshot.atr = indicators.get(
            "atr"
        )

        snapshot.bb_upper = indicators.get(
            "bb_upper"
        )

        snapshot.bb_middle = indicators.get(
            "bb_middle"
        )

        snapshot.bb_lower = indicators.get(
            "bb_lower"
        )

        # ==========================================
        # PATTERNS
        # ==========================================

        if patterns:

            strongest = max(
                patterns,
                key=lambda x:
                x.get(
                    "confidence",
                    0
                )
            )

            snapshot.pattern = (
                strongest.get(
                    "pattern",
                    ""
                )
            )

            snapshot.pattern_confidence = (
                strongest.get(
                    "confidence",
                    0
                )
            )

        # ==========================================
        # SMART MONEY
        # ==========================================

        snapshot.bos = bool(
            smart_money.get(
                "bos",
                False
            )
        )

        snapshot.choch = bool(
            smart_money.get(
                "choch",
                False
            )
        )

        snapshot.liquidity_sweep = bool(
            smart_money.get(
                "liquidity_sweep",
                False
            )
        )

        snapshot.fair_value_gap = bool(
            smart_money.get(
                "fvg",
                False
            )
        )

        snapshot.order_block = (
            smart_money.get(
                "order_block",
                ""
            )
        )

        # ==========================================
        # MARKET
        # ==========================================

        snapshot.market_trend = (
            market_context.get(
                "trend",
                ""
            )
        )

        snapshot.trading_session = (
            market_context.get(
                "session",
                ""
            )
        )

        snapshot.volatility = (
            market_context.get(
                "volatility",
                ""
            )
        )

        snapshot.news_impact = (
            market_context.get(
                "news_impact",
                ""
            )
        )

        return snapshot