from .snapshot_builder import (
    SnapshotBuilder
)

from .result_saver import (
    ResultSaver
)


class ReplayEngine:

    def __init__(
        self,
        indicator_agent,
        pattern_agent,
        smart_money_agent,
        decision_agent,
        simulator
    ):

        self.indicator_agent = (
            indicator_agent
        )

        self.pattern_agent = (
            pattern_agent
        )

        self.smart_money_agent = (
            smart_money_agent
        )

        self.decision_agent = (
            decision_agent
        )

        self.simulator = simulator

        self.snapshot_builder = (
            SnapshotBuilder()
        )

        self.result_saver = (
            ResultSaver()
        )

    def process(
        self,
        context
    ):

        # ==========================================
        # 1. ANALYZE MARKET
        # ==========================================

        indicators = (
            self.indicator_agent
            .analyze(
                context
            )
        )

        patterns = (
            self.pattern_agent
            .analyze(
                context.candles
            )
        )

        smart_money = (
            self.smart_money_agent
            .analyze(
                context.candles
            )
        )

        # ==========================================
        # 2. BUILD MARKET SNAPSHOT
        # ==========================================

        market_data = {

            "trend":
                context.trend,

            "session":
                context.session,

            "volatility":
                context.volatility,

            "news_impact":
                context.news_impact

        }

        snapshot = (

            self.snapshot_builder

            .build(

                indicators,

                patterns,

                smart_money,

                market_data

            )

        )

        # ==========================================
        # 3. DECISION
        # ==========================================

        trade = (

            self.decision_agent

            .analyze(

                context

            )


        )

        # ==========================================
        # 4. NO TRADE
        # ==========================================

        if not trade:

            return None

        # ==========================================
        # 5. SIMULATE
        # ==========================================
        if (
            low <= trade.stop_loss
            and high >= trade.take_profit
        ):

            return {
                "result": "AMBIGUOUS",
                "exit_price": None,
                "exit_time": candle.timestamp
            }
        RESULTS = [
            ("TP", "Take Profit"),
            ("SL", "Stop Loss"),
            ("TIMEOUT", "Timeout"),
            ("AMBIGUOUS", "Ambiguous"),
            ("NONE", "Neither"),
        ]
        result = (

            self.simulator

            .run(

                trade

            )

        )

        # ==========================================
        # 6. SAVE RESULT + FEATURES
        # ==========================================

        return (

            self.result_saver

            .save(

                trade,

                snapshot,

                result

            )

        )
   
    
