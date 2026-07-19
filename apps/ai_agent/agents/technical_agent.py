from apps.ai_agent.schemas.agent_schema import (
    AgentResult
)


class TechnicalAgent:

    def analyze(

        self,

        market_data

    ):

        score = 0

        reasons = []

        # ==========================================
        # EMA TREND
        # ==========================================

        if (

            market_data["ema20"]

            >

            market_data["ema50"]

            >

            market_data["ema200"]

        ):

            score += 2

            reasons.append(

                "EMA structure is bullish."

            )

        elif (

            market_data["ema20"]

            <

            market_data["ema50"]

            <

            market_data["ema200"]

        ):

            score -= 2

            reasons.append(

                "EMA structure is bearish."

            )

        # ==========================================
        # RSI
        # ==========================================

        rsi = market_data["rsi"]

        if 50 <= rsi <= 70:

            score += 1

            reasons.append(

                "RSI supports bullish momentum."

            )

        elif 30 <= rsi < 50:

            score -= 1

            reasons.append(

                "RSI supports bearish momentum."

            )

        # ==========================================
        # MACD
        # ==========================================

        if (

            market_data["macd"]

            >

            market_data["macd_signal"]

        ):

            score += 1

            reasons.append(

                "MACD is bullish."

            )

        else:

            score -= 1

            reasons.append(

                "MACD is bearish."

            )

        # ==========================================
        # SIGNAL
        # ==========================================

        if score >= 3:

            signal = "BUY"

        elif score <= -3:

            signal = "SELL"

        else:

            signal = "WAIT"

        confidence = min(

            abs(score) / 4,

            1

        )

        return AgentResult(

            agent_name="TechnicalAgent",

            signal=signal,

            confidence=confidence,

            reasoning=" ".join(
                reasons
            ),

            data={

                "score": score

            }

        )