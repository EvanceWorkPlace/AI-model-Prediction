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