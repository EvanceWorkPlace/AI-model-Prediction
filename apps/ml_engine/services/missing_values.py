import pandas as pd

from apps.ml_engine.ml.dataset import (
    NUMERIC_FEATURES,
    BOOLEAN_FEATURES,
    CATEGORICAL_FEATURES
)


class MissingValueHandler:

    def process(self, dataframe):

        df = dataframe.copy()

        # ==========================================
        # NUMERIC FEATURES
        # ==========================================

        for column in NUMERIC_FEATURES:

            if column in df.columns:

                df[column] = (

                    df[column]

                    .fillna(
                        df[column]
                        .median()
                    )

                )

        # ==========================================
        # BOOLEAN FEATURES
        # ==========================================

        for column in BOOLEAN_FEATURES:

            if column in df.columns:

                df[column] = (

                    df[column]

                    .fillna(0)

                    .astype(int)

                )

        # ==========================================
        # CATEGORICAL FEATURES
        # ==========================================

        for column in CATEGORICAL_FEATURES:

            if column in df.columns:

                df[column] = (

                    df[column]

                    .fillna(
                        "Unknown"
                    )

                    .astype(str)

                )

        return df