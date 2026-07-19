import pandas as pd
import joblib
import os
from apps.ml_engine.ml.dataset import (
    FEATURE_COLUMNS
)


class PreprocessingService:

    def split_time_series(
        self,
        dataframe,
        train_ratio=0.70,
        validation_ratio=0.15
    ):

        df = dataframe.sort_values(
            "timestamp"
        ).reset_index(drop=True)

        total = len(df)

        train_end = int(
            total * train_ratio
        )

        validation_end = int(

            total
            * (
                train_ratio
                +
                validation_ratio
            )

        )

        train = df.iloc[
            :train_end
        ]

        validation = df.iloc[
            train_end:validation_end
        ]

        test = df.iloc[
            validation_end:
        ]

        X_train = train[
            FEATURE_COLUMNS
        ]

        y_train = train[
            "label"
        ]

        X_validation = validation[
            FEATURE_COLUMNS
        ]

        y_validation = validation[
            "label"
        ]

        X_test = test[
            FEATURE_COLUMNS
        ]

        y_test = test[
            "label"
        ]

        return {

            "X_train": X_train,

            "y_train": y_train,

            "X_validation":
                X_validation,

            "y_validation":
                y_validation,

            "X_test": X_test,

            "y_test": y_test,

        }
    

from sklearn.preprocessing import OneHotEncoder

from apps.ml_engine.ml.dataset import (
    CATEGORICAL_FEATURES
)


class FeatureEncoder:

    def __init__(self):

        self.encoder = OneHotEncoder(

            handle_unknown="ignore",

            sparse_output=False

        )

    def fit_transform(
        self,
        dataframe
    ):

        encoded = (

            self.encoder

            .fit_transform(

                dataframe[
                    CATEGORICAL_FEATURES
                ]

            )

        )

        columns = (

            self.encoder

            .get_feature_names_out(

                CATEGORICAL_FEATURES

            )

        )

        return encoded, columns

    def transform(
        self,
        dataframe
    ):

        return (

            self.encoder

            .transform(

                dataframe[
                    CATEGORICAL_FEATURES
                ]

            )

        )
    def save(self, path):

        os.makedirs(

            os.path.dirname(path),

            exist_ok=True

        )

        joblib.dump(

            self,

            path

        )


    @staticmethod
    def load(path):

        return joblib.load(

            path

        )