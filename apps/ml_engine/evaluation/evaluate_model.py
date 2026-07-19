import joblib

from apps.ml_engine.evaluation.evaluation_report import (
    EvaluationReport
)

from apps.ml_engine.evaluation.ml_backtest import (
    MLBacktest
)


class ModelEvaluator:

    def evaluate(

        self,

        model,

        X_test,

        test_dataframe

    ):

        probabilities = (

            model

            .predict_proba(

                X_test

            )[:, 1]

        )

        # ==========================================
        # SIMULATE ML TRADES
        # ==========================================

        backtest = MLBacktest()

        trades = (

            backtest

            .run(

                test_dataframe,

                probabilities,

                threshold=0.60

            )

        )

        # ==========================================
        # TRUE LABELS
        # ==========================================

        y_true = (

            test_dataframe[
                "label"
            ]

        )

        # ==========================================
        # GENERATE REPORT
        # ==========================================

        report = (

            EvaluationReport()

            .generate(

                y_true,

                probabilities,

                trades

            )

        )

        return report