from apps.ai_agent.opportunity.opportunity_score import (
    OpportunityScore
)

from apps.ai_agent.opportunity.direction_engine import (
    DirectionEngine
)


class OpportunityScanner:

    def __init__(self):

        self.score_engine = (

            OpportunityScore()

        )

        self.direction_engine = (

            DirectionEngine()

        )

    def scan(

        self,

        pair,

        technical_result,

        mtf_result,

        smc_result,

        pattern_result,

        ml_result,

        trading_window,

        volatility_score=0,

        risk_reward_score=0

    ):

        # ==========================================
        # TECHNICAL
        # ==========================================

        technical_score = (

            technical_result

            .get(

                "confidence",

                0

            )

            * 100

        )

        technical_signal = (

            technical_result

            .get(

                "signal",

                "WAIT"

            )

        )

        # ==========================================
        # MTF
        # ==========================================

        mtf_alignment = (

            mtf_result

            .get(

                "alignment",

                {}

            )

        )

        mtf_score = (

            mtf_alignment

            .get(

                "alignment_score",

                0

            )

            * 100

        )

        mtf_signal = (

            mtf_alignment

            .get(

                "direction",

                "WAIT"

            )

        )

        # ==========================================
        # SMC
        # ==========================================

        smc_score = (

            smc_result

            .get(

                "confidence",

                0

            )

            * 100

        )

        smc_signal = (

            smc_result

            .get(

                "signal",

                "WAIT"

            )

        )

        # ==========================================
        # PATTERN
        # ==========================================

        pattern_score = (

            pattern_result

            .get(

                "confidence",

                0

            )

            * 100

        )

        pattern_signal = (

            pattern_result

            .get(

                "signal",

                "WAIT"

            )

        )

        # ==========================================
        # ML
        # ==========================================

        ml_probability = (

            ml_result

            .get(

                "probability",

                0

            )

        )

        ml_score = (

            ml_probability

            * 100

        )

        ml_signal = (

            ml_result

            .get(

                "signal",

                "WAIT"

            )

        )

        # ==========================================
        # SESSION
        # ==========================================

        session_score = (

            trading_window

            .get(

                "session_score",

                0

            )

            * 100

        )

        # ==========================================
        # FINAL SCORE
        # ==========================================

        total_score = (

            self.score_engine

            .calculate(

                technical=technical_score,

                multi_timeframe=mtf_score,

                smc=smc_score,

                pattern=pattern_score,

                ml=ml_score,

                session=session_score,

                volatility=volatility_score,

                risk_reward=risk_reward_score

            )

        )

        # ==========================================
        # DIRECTION
        # ==========================================

        direction = (

            self.direction_engine

            .determine(

                [

                    {

                        "direction":
                            technical_signal,

                        "score":
                            technical_score

                    },

                    {

                        "direction":
                            mtf_signal,

                        "score":
                            mtf_score

                    },

                    {

                        "direction":
                            smc_signal,

                        "score":
                            smc_score

                    },

                    {

                        "direction":
                            pattern_signal,

                        "score":
                            pattern_score

                    },

                    {

                        "direction":
                            ml_signal,

                        "score":
                            ml_score

                    }

                ]

            )

        )

        return {

            "pair":
                pair,

            "direction":
                direction[

                    "direction"

                ],

            "score":
                total_score,

            "buy_score":
                direction[

                    "buy_score"

                ],

            "sell_score":
                direction[

                    "sell_score"

                ],

            "session":
                trading_window.get(

                    "session"

                ),

            "session_score":
                session_score,

            "components": {

                "technical":
                    technical_score,

                "multi_timeframe":
                    mtf_score,

                "smc":
                    smc_score,

                "pattern":
                    pattern_score,

                "ml":
                    ml_score,

                "volatility":
                    volatility_score,

                "risk_reward":
                    risk_reward_score

            }

        }