class TimeSeriesSplitter:

    def split(

        self,

        dataframe,

        train_ratio=0.70,

        validation_ratio=0.15

    ):

        df = (

            dataframe

            .sort_values(
                "timestamp"
            )

            .reset_index(
                drop=True
            )

        )

        total = len(df)

        train_end = int(

            total
            *
            train_ratio

        )

        validation_end = int(

            total
            *
            (
                train_ratio
                +
                validation_ratio
            )

        )

        train = df.iloc[

            :train_end

        ]

        validation = df.iloc[

            train_end:
            validation_end

        ]

        test = df.iloc[

            validation_end:

        ]

        return {

            "train":
                train,

            "validation":
                validation,

            "test":
                test

        }
    
from apps.ml_engine.services.time_splitter import (
    TimeSeriesSplitter
)

from apps.ml_engine.services.preprocessor import (
    MLPreprocessor
)


splitter = TimeSeriesSplitter()

preprocessor = MLPreprocessor()


splits = splitter.split(
    dataframe
)


X_train, y_train = (

    preprocessor

    .fit_transform(

        splits["train"]

    )

)


X_validation = (

    preprocessor

    .transform(

        splits["validation"]

    )

)

y_validation = (

    splits["validation"]

    ["label"]

)


X_test = (

    preprocessor

    .transform(

        splits["test"]

    )

)

y_test = (

    splits["test"]

    ["label"]

)