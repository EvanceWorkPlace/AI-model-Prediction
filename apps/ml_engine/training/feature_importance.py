import pandas as pd


class FeatureImportanceAnalyzer:

    def analyze(

        self,

        model,

        feature_names

    ):

        importance = (

            model

            .feature_importances_

        )

        dataframe = pd.DataFrame({

            "feature":
                feature_names,

            "importance":
                importance

        })

        return (

            dataframe

            .sort_values(

                "importance",

                ascending=False

            )

            .reset_index(

                drop=True

            )

        )