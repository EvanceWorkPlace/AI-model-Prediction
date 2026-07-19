import joblib

from apps.ml_engine.ml.model_config import (

    MODEL_PATH,

    PREPROCESSOR_PATH

)


class ForexPredictor:

    def __init__(self):

        self.model = joblib.load(

            MODEL_PATH

        )

        self.preprocessor = (

            joblib.load(

                PREPROCESSOR_PATH

            )

        )

    def predict(

        self,

        dataframe

    ):

        # ==========================================
        # PREPROCESS
        # ==========================================

        X = (

            self.preprocessor

            .transform(

                dataframe

            )

        )

        # ==========================================
        # PREDICT PROBABILITY
        # ==========================================

        probability = (

            self.model

            .predict_proba(

                X

            )[:, 1]

        )

        # ==========================================
        # RESULT
        # ==========================================

        return {

            "tp_probability":

                float(

                    probability[0]

                ),

            "sl_probability":

                float(

                    1
                    -
                    probability[0]

                )

        }