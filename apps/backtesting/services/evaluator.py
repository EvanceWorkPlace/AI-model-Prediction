class PerformanceEvaluator:

    def calculate(self, trades):

        total = len(trades)

        wins = sum(

            1

            for t in trades

            if t.result == "TP"

        )

        losses = sum(

            1

            for t in trades

            if t.result == "SL"

        )

        win_rate = 0

        if total:

            win_rate = (wins / total) * 100

        return {

            "total": total,

            "wins": wins,

            "losses": losses,

            "win_rate": round(

                win_rate,

                2

            )

        }