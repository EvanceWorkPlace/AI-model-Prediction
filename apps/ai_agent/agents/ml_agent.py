from apps.ai_agent.schemas.agent_schema import (
    AgentResult
)

from apps.ml_engine.inference.predictor import (
    ForexPredictor
)


class MLAgent:

    def __init__(self):

        self.predictor = (

            ForexPredictor()

        )

    def analyze(

        self,

        feature_dataframe

    ):

        result = (

            self.predictor

            .predict(

                feature_dataframe

            )

        )

        tp_probability = (

            result[
                "tp_probability"
            ]

        )

        sl_probability = (

            result[
                "sl_probability"
            ]

        )

        if tp_probability >= 0.60:

            signal = "BUY"

        else:

            signal = "WAIT"

        return AgentResult(

            agent_name="MLAgent",

            signal=signal,

            confidence=tp_probability,

            reasoning=(

                f"Model estimates "
                f"{tp_probability:.2%} "
                f"probability of TP."

            ),

            data={

                "tp_probability":
                    tp_probability,

                "sl_probability":
                    sl_probability

            }

        )