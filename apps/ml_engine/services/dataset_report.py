class DatasetReport:

    def generate(
        self,
        dataframe
    ):

        balance = (

            dataframe[
                "label"
            ]

            .value_counts()

        )

        total = len(
            dataframe
        )

        wins = int(

            balance.get(
                1,
                0
            )

        )

        losses = int(

            balance.get(
                0,
                0
            )

        )

        return {

            "total_samples":
                total,

            "wins":
                wins,

            "losses":
                losses,

            "win_ratio":

                round(

                    wins
                    /
                    total
                    *
                    100,

                    2

                )
                if total
                else 0,

            "start_date":

                str(

                    dataframe[
                        "timestamp"
                    ]

                    .min()

                ),

            "end_date":

                str(

                    dataframe[
                        "timestamp"
                    ]

                    .max()

                ),

            "features":

                len(
                    dataframe.columns
                )

        }