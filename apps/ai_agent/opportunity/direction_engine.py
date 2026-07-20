class DirectionEngine:

    def determine(

        self,

        signals

    ):

        buy_score = 0

        sell_score = 0

        for signal in signals:

            direction = signal.get(

                "direction",

                "WAIT"

            )

            score = signal.get(

                "score",

                0

            )

            if direction == "BUY":

                buy_score += score

            elif direction == "SELL":

                sell_score += score

        if buy_score > sell_score:

            direction = "BUY"

        elif sell_score > buy_score:

            direction = "SELL"

        else:

            direction = "WAIT"

        return {

            "direction":
                direction,

            "buy_score":
                round(

                    buy_score,

                    2

                ),

            "sell_score":
                round(

                    sell_score,

                    2

                )

        }