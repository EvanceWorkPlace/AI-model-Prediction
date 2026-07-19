from .classification_metrics import (
    ClassificationMetrics
)

from .trading_metrics import (
    TradingMetrics
)

from .threshold_analysis import (
    ThresholdAnalyzer
)


class EvaluationReport:

    def generate(

        self,

        y_true,

        probabilities,

        trades

    ):

        predictions = (

            probabilities
            >= 0.50

        ).astype(int)

        classification = (

            ClassificationMetrics()

            .calculate(

                y_true,

                predictions,

                probabilities

            )

        )

        trading = (

            TradingMetrics()

            .calculate(

                trades

            )

        )

        thresholds = (

            ThresholdAnalyzer()

            .analyze(

                y_true,

                probabilities

            )

        )

        return {

            "classification":

                classification,

            "trading":

                trading,

            "threshold_analysis":

                thresholds

        }