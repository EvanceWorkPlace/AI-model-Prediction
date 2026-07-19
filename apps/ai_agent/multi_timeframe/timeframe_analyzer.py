from apps.ai_agent.schemas.agent_schema import (
    AgentResult
)


class TimeframeAnalyzer:

   def analyze(

    self,

    market_data,

    feature_dataframe,

    market_data_by_timeframe

):

        score = 0

        reasons = []

        # ==========================================
        # EMA STRUCTURE
        # ==========================================

        ema20 = market_data.get(
            "ema20"
        )

        ema50 = market_data.get(
            "ema50"
        )

        ema200 = market_data.get(
            "ema200"
        )

        if all(

            value is not None

            for value in [

                ema20,

                ema50,

                ema200

            ]

        ):

            if (

                ema20
                >
                ema50
                >
                ema200

            ):

                score += 2

                reasons.append(

                    "Bullish EMA alignment."

                )

            elif (

                ema20
                <
                ema50
                <
                ema200

            ):

                score -= 2

                reasons.append(

                    "Bearish EMA alignment."

                )

        # ==========================================
        # RSI
        # ==========================================

        rsi = market_data.get(
            "rsi"
        )

        if rsi is not None:

            if 50 <= rsi <= 70:

                score += 1

                reasons.append(

                    "Bullish RSI momentum."

                )

            elif 30 <= rsi < 50:

                score -= 1

                reasons.append(

                    "Bearish RSI momentum."

                )

        # ==========================================
        # MARKET STRUCTURE
        # ==========================================

        bos = market_data.get(
            "bos"
        )

        if bos == "bullish":

            score += 2

            reasons.append(

                "Bullish break of structure."

            )

        elif bos == "bearish":

            score -= 2

            reasons.append(

                "Bearish break of structure."

            )

        # ==========================================
        # SIGNAL
        # ==========================================

        if score >= 2:

            signal = "BUY"

        elif score <= -2:

            signal = "SELL"

        else:

            signal = "WAIT"

        confidence = min(

            abs(score) / 5,

            1.0

        )

        return AgentResult(

            agent_name=(

                f"TimeframeAgent_{timeframe}"

            ),

            signal=signal,

            confidence=confidence,

            reasoning=" ".join(

                reasons

            ),

            data={

                "timeframe":
                    timeframe,

                "score":
                    score

            }

        )
multi_timeframe_result = (

    self.multi_timeframe

    .analyze(

        market_data_by_timeframe

    )

)