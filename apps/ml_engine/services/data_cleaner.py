import numpy as np
import pandas as pd


class DataCleaner:

    def clean(self, dataframe):

        df = dataframe.copy()

        # ==========================================
        # SORT CHRONOLOGICALLY
        # ==========================================

        df = df.sort_values(
            "timestamp"
        ).reset_index(
            drop=True
        )

        # ==========================================
        # REMOVE DUPLICATES
        # ==========================================

        df = df.drop_duplicates(
            subset=[
                "timestamp",
                "label"
            ]
        )

        # ==========================================
        # REPLACE INFINITE VALUES
        # ==========================================

        df = df.replace(

            [
                np.inf,
                -np.inf
            ],

            np.nan

        )

        # ==========================================
        # REMOVE INVALID TARGETS
        # ==========================================

        df = df[
            df["label"].isin(
                [0, 1]
            )
        ]

        # ==========================================
        # RESET INDEX
        # ==========================================

        df = df.reset_index(
            drop=True
        )

        return df