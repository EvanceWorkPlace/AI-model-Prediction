from apps.ai_agent.schemas.agent_schema import (
    AgentResult
)


class PatternAgent:

    def analyze(

        self,

        market_data

    ):

        pattern = (

            market_data.get(

                "candlestick_pattern",

                "NONE"

            )

        )

        confidence = (

            market_data.get(

                "pattern_confidence",

                0

            )

        )

        if pattern in [

            "bullish_engulfing",

            "hammer",

            "morning_star"

        ]:

            signal = "BUY"

        elif pattern in [

            "bearish_engulfing",

            "shooting_star",

            "evening_star"

        ]:

            signal = "SELL"

        else:

            signal = "WAIT"

        return AgentResult(

            agent_name="PatternAgent",

            signal=signal,

            confidence=confidence,

            reasoning=(

                f"Detected pattern: "
                f"{pattern}."

            ),

            data={

                "pattern":
                    pattern

            }

        )