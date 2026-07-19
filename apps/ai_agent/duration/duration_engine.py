from apps.ai_agent.market_sessions.trading_window import (
    TradingWindowEngine
)

from apps.ai_agent.duration.duration_engine import (
    DurationEngine
)



class DurationEngine:

    def calculate(

        self,

        performance

    ):

        if not performance:

            return {

                "expected_duration_minutes":
                    None,

                "maximum_duration_minutes":
                    None,

                "confidence":
                    0

            }

        median = (

            performance.get(

                "median_duration_minutes",

                0

            )

        )

        average = (

            performance.get(

                "average_duration_minutes",

                0

            )

        )

        if median <= 0:

            return {

                "expected_duration_minutes":
                    None,

                "maximum_duration_minutes":
                    None,

                "confidence":
                    0

            }

        # Use median as primary estimate.
        expected_duration = median

        # Initial risk-management ceiling.
        maximum_duration = max(

            median * 2,

            average

        )

        return {

            "expected_duration_minutes":

                round(

                    expected_duration

                ),

            "maximum_duration_minutes":

                round(

                    maximum_duration

                ),

            "confidence":
                0.70

        }