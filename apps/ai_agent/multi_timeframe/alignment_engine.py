from apps.ai_agent.multi_timeframe.timeframe_config import (
    TIMEFRAME_CONFIG
)


class AlignmentEngine:

    def analyze(

        self,

        timeframe_results

    ):

        buy_score = 0

        sell_score = 0

        timeframe_details = {}

        for timeframe, result in (

            timeframe_results.items()

        ):

            config = (

                TIMEFRAME_CONFIG[

                    timeframe

                ]

            )

            weight = (

                config[
                    "weight"
                ]

            )

            signal = (

                result.signal

            )

            confidence = (

                result.confidence

            )

            weighted_score = (

                weight
                *
                confidence

            )

            if signal == "BUY":

                buy_score += (

                    weighted_score

                )

            elif signal == "SELL":

                sell_score += (

                    weighted_score

                )

            timeframe_details[

                timeframe

            ] = {

                "signal":
                    signal,

                "confidence":
                    confidence,

                "role":
                    config["role"],

                "weight":
                    weight

            }

        # ==========================================
        # DETERMINE DIRECTION
        # ==========================================

        if buy_score > sell_score:

            direction = "BUY"

        elif sell_score > buy_score:

            direction = "SELL"

        else:

            direction = "WAIT"

        # ==========================================
        # ALIGNMENT SCORE
        # ==========================================

        total_score = (

            buy_score
            +
            sell_score

        )

        if total_score > 0:

            alignment = (

                max(

                    buy_score,

                    sell_score

                )
                /
                total_score

            )

        else:

            alignment = 0

        # ==========================================
        # CONFLICT DETECTION
        # ==========================================

        signals = [

            result.signal

            for result

            in timeframe_results.values()

            if result.signal != "WAIT"

        ]

        has_conflict = (

            "BUY" in signals

            and

            "SELL" in signals

        )

        if has_conflict:

            status = "CONFLICT"

        elif alignment >= 0.75:

            status = "STRONG_ALIGNMENT"

        elif alignment >= 0.60:

            status = "MODERATE_ALIGNMENT"

        else:

            status = "WEAK_ALIGNMENT"

        return {

            "direction":
                direction,

            "alignment_score":
                round(

                    alignment,

                    4

                ),

            "status":
                status,

            "has_conflict":
                has_conflict,

            "buy_score":
                round(

                    buy_score,

                    4

                ),

            "sell_score":
                round(

                    sell_score,

                    4

                ),

            "timeframes":
                timeframe_details

        }