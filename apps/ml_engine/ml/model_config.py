PREPROCESSOR_PATH = (
    "ml_models/"
    "forex_tp_probability_preprocessor.joblib"
)

from apps.ml_engine.ml.model_config import (
    PREPROCESSOR_PATH
)

preprocessor = MLPreprocessor()

preprocessor.save(

    PREPROCESSOR_PATH

)