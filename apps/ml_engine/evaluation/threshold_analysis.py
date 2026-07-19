class ThresholdAnalyzer:

    def analyze(

        self,

        y_true,

        probabilities

    ):

        results = []

        thresholds = [

            0.50,

            0.55,

            0.60,

            0.65,

            0.70,

            0.75,

            0.80,

            0.85,

            0.90

        ]

        for threshold in thresholds:

            predictions = (

                probabilities
                >= threshold

            ).astype(int)

            trades = (

                predictions
                == 1

            ).sum()

            wins = (

                (
                    predictions
                    == 1
                )
                &
                (
                    y_true
                    == 1
                )

            ).sum()

            win_rate = (

                wins
                /
                trades

            ) if trades else 0

            results.append({

                "threshold":
                    threshold,

                "trades":
                    int(trades),

                "wins":
                    int(wins),

                "win_rate":
                    round(
                        win_rate * 100,
                        2
                    )

            })

        return results