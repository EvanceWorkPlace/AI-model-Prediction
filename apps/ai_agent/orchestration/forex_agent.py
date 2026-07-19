from apps.ai_agent.agents.technical_agent import (
    TechnicalAgent
)

from apps.ai_agent.agents.smc_agent import (
    SMCAgent
)

from apps.ai_agent.agents.pattern_agent import (
    PatternAgent
)

from apps.ai_agent.agents.ml_agent import (
    MLAgent
)

from apps.ai_agent.agents.risk_agent import (
    RiskAgent
)

from apps.ai_agent.services.confidence_service import (
    ConfidenceService
)

from apps.ai_agent.decision.decision_engine import (
    DecisionEngine
)


class ForexAIAgent:

    def __init__(self):

        self.technical = (
            TechnicalAgent()
        )

        self.smc = (
            SMCAgent()
        )

        self.pattern = (
            PatternAgent()
        )

        self.ml = (
            MLAgent()
        )

        self.risk = (
            RiskAgent()
        )

        self.confidence = (
            ConfidenceService()
        )

        self.decision = (
            DecisionEngine()
        )

    def analyze(

        self,

        market_data,

        feature_dataframe

    ):

        # ==========================================
        # 1. TECHNICAL ANALYSIS
        # ==========================================

        technical_result = (

            self.technical

            .analyze(

                market_data

            )

        )

        # ==========================================
        # 2. SMC
        # ==========================================

        smc_result = (

            self.smc

            .analyze(

                market_data

            )

        )

        # ==========================================
        # 3. CANDLESTICK
        # ==========================================

        pattern_result = (

            self.pattern

            .analyze(

                market_data

            )

        )

        # ==========================================
        # 4. MACHINE LEARNING
        # ==========================================

        ml_result = (

            self.ml

            .analyze(

                feature_dataframe

            )

        )

        # ==========================================
        # 5. AGGREGATE
        # ==========================================

        results = [

            technical_result,

            smc_result,

            pattern_result,

            ml_result

        ]

        aggregated = (

            self.confidence

            .calculate(

                results

            )

        )

        # ==========================================
        # 6. RISK
        # ==========================================

        risk_result = (

            self.risk

            .analyze(

                market_data,

                aggregated[
                    "signal"
                ]

            )

        )

        # ==========================================
        # 7. FINAL DECISION
        # ==========================================

        final_decision = (

            self.decision

            .decide(

                aggregated,

                risk_result

            )

        )

        return {

            "decision":
                final_decision,

            "agents": {

                "technical":
                    technical_result,

                "smc":
                    smc_result,

                "pattern":
                    pattern_result,

                "ml":
                    ml_result,

                "risk":
                    risk_result

            }

        }