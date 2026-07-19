from apps.ai_agent.multi_timeframe.timeframe_analyzer import (
    TimeframeAnalyzer
)

from apps.ai_agent.multi_timeframe.alignment_engine import (
    AlignmentEngine
)

from apps.ai_agent.multi_timeframe.entry_confirmation import (
    EntryConfirmation
)


class MultiTimeframeEngine:

    TIMEFRAMES = [

        "1D",

        "4H",

        "1H",

        "15M",

        "5M"

    ]

    def __init__(self):

        self.analyzer = (

            TimeframeAnalyzer()

        )

        self.alignment = (

            AlignmentEngine()

        )

        self.confirmation = (

            EntryConfirmation()

        )

    def analyze(

        self,

        market_data_by_timeframe

    ):

        results = {}

        # ==========================================
        # ANALYZE EACH TIMEFRAME
        # ==========================================

        for timeframe in self.TIMEFRAMES:

            data = (

                market_data_by_timeframe

                .get(

                    timeframe,

                    {}

                )

            )

            results[timeframe] = (

                self.analyzer

                .analyze(

                    timeframe,

                    data

                )

            )

        # ==========================================
        # ALIGNMENT
        # ==========================================

        alignment = (

            self.alignment

            .analyze(

                results

            )

        )

        # ==========================================
        # ENTRY CONFIRMATION
        # ==========================================

        confirmation = (

            self.confirmation

            .evaluate(

                results,

                alignment

            )

        )

        return {

            "timeframes":

                results,

            "alignment":

                alignment,

            "confirmation":

                confirmation

        }