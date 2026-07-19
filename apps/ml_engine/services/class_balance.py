class ClassBalanceAnalyzer:

    def analyze(
        self,
        dataframe
    ):

        counts = (

            dataframe[
                "label"
            ]

            .value_counts()

        )

        total = len(
            dataframe
        )

        positive = int(

            counts.get(
                1,
                0
            )

        )

        negative = int(

            counts.get(
                0,
                0
            )

        )

        return {

            "total":
                total,

            "positive":
                positive,

            "negative":
                negative,

            "positive_ratio":

                round(

                    positive
                    /
                    total,

                    4

                )
                if total
                else 0,

            "negative_ratio":

                round(

                    negative
                    /
                    total,

                    4

                )
                if total
                else 0

        }