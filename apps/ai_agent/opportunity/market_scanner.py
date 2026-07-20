from apps.ai_agent.opportunity.pair_universe import (
    get_forex_pairs
)

from apps.ai_agent.opportunity.opportunity_scanner import (
    OpportunityScanner
)

from apps.ai_agent.opportunity.ranking_engine import (
    RankingEngine
)

from apps.ai_agent.opportunity.opportunity_filter import (
    OpportunityFilter
)

from apps.ai_agent.opportunity.opportunity_label import (
    OpportunityLabel
)


class MarketScanner:

    def __init__(self):

        self.pairs = get_forex_pairs()

        self.scanner = (

            OpportunityScanner()

        )

        self.ranking = (

            RankingEngine()

        )

        self.filter = (

            OpportunityFilter()

        )

        self.label = (

            OpportunityLabel()

        )

    def scan_market(

        self,

        pair_analysis

    ):

        opportunities = []

        for pair in self.pairs:

            analysis = (

                pair_analysis

                .get(

                    pair

                )

            )

            if not analysis:

                continue

            opportunity = (

                self.scanner

                .scan(

                    pair=pair,

                    technical_result=(

                        analysis[
                            "technical"
                        ]

                    ),

                    mtf_result=(

                        analysis[
                            "multi_timeframe"
                        ]

                    ),

                    smc_result=(

                        analysis[
                            "smc"
                        ]

                    ),

                    pattern_result=(

                        analysis[
                            "pattern"
                        ]

                    ),

                    ml_result=(

                        analysis[
                            "ml"
                        ]

                    ),

                    trading_window=(

                        analysis[
                            "trading_window"
                        ]

                    ),

                    volatility_score=(

                        analysis.get(

                            "volatility_score",

                            0

                        )

                    ),

                    risk_reward_score=(

                        analysis.get(

                            "risk_reward_score",

                            0

                        )

                    )

                )

            )

            opportunity[

                "label"

            ] = self.label.get_label(

                opportunity[

                    "score"

                ]

            )

            opportunities.append(

                opportunity

            )

        # ==========================================
        # FILTER
        # ==========================================

        valid_opportunities = (

            self.filter

            .filter(

                opportunities

            )

        )

        # ==========================================
        # RANK
        # ==========================================

        ranked = (

            self.ranking

            .rank(

                valid_opportunities

            )

        )

        return ranked