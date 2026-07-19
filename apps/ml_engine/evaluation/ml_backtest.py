class MLBacktest:

    def run(

        self,

        dataframe,

        probabilities,

        threshold=0.60,

        risk_per_trade=100

    ):

        trades = []

        for index, probability in enumerate(

            probabilities

        ):

            if probability < threshold:

                continue

            row = dataframe.iloc[
                index
            ]

            if row["label"] == 1:

                profit = (

                    risk_per_trade
                    *
                    row.get(
                        "reward_risk",
                        1
                    )

                )

            else:

                profit = (

                    -risk_per_trade

                )

            trades.append({

                "profit":
                    profit,

                "probability":
                    float(
                        probability
                    ),

                "result":

                    "TP"

                    if row["label"] == 1

                    else "SL"

            })

        return trades