from apps.ai_agent.schemas.agent_schema import (
    AgentResult
)


class SMCAgent:

    def analyze(

        self,

        market_data

    ):

        score = 0

        reasons = []

        # ==========================================
        # BREAK OF STRUCTURE
        # ==========================================

        if market_data.get(
            "bos"
        ) == "bullish":

            score += 2

            reasons.append(

                "Bullish break of structure detected."

            )

        elif market_data.get(
            "bos"
        ) == "bearish":

            score -= 2

            reasons.append(

                "Bearish break of structure detected."

            )

        # ==========================================
        # LIQUIDITY SWEEP
        # ==========================================

        if market_data.get(

            "liquidity_sweep"

        ) == "bullish":

            score += 2

            reasons.append(

                "Bullish liquidity sweep detected."

            )

        elif market_data.get(

            "liquidity_sweep"

        ) == "bearish":

            score -= 2

            reasons.append(

                "Bearish liquidity sweep detected."

            )

        # ==========================================
        # FVG
        # ==========================================

        if market_data.get(

            "fair_value_gap"

        ) == "bullish":

            score += 1

            reasons.append(

                "Bullish fair value gap detected."

            )

        elif market_data.get(

            "fair_value_gap"

        ) == "bearish":

            score -= 1

            reasons.append(

                "Bearish fair value gap detected."

            )

        # ==========================================
        # FINAL
        # ==========================================

        if score >= 3:

            signal = "BUY"

        elif score <= -3:

            signal = "SELL"

        else:

            signal = "WAIT"

        confidence = min(

            abs(score) / 5,

            1

        )

        return AgentResult(

            agent_name="SMCAgent",

            signal=signal,

            confidence=confidence,

            reasoning=" ".join(
                reasons
            ),

            data={

                "score": score

            }

        )