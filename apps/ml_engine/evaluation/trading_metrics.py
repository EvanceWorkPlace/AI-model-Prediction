import numpy as np


class TradingMetrics:

    def calculate(
        self,
        trades,
        initial_balance=10000
    ):

        if not trades:

            return {

                "total_trades": 0,

                "win_rate": 0,

                "profit_factor": 0,

                "expectancy": 0,

                "max_drawdown": 0,

                "sharpe_ratio": 0,

                "total_return": 0

            }

        profits = []

        equity = []

        balance = initial_balance

        wins = 0

        losses = 0

        gross_profit = 0

        gross_loss = 0

        for trade in trades:

            profit = float(
                trade["profit"]
            )

            profits.append(
                profit
            )

            balance += profit

            equity.append(
                balance
            )

            if profit > 0:

                wins += 1

                gross_profit += profit

            elif profit < 0:

                losses += 1

                gross_loss += abs(
                    profit
                )

        total_trades = len(
            trades
        )

        win_rate = (

            wins
            /
            total_trades

        ) if total_trades else 0

        profit_factor = (

            gross_profit
            /
            gross_loss

        ) if gross_loss > 0 else 0

        average_profit = (

            np.mean(
                profits
            )

        )

        returns = np.array(
            profits
        )

        if len(
            returns
        ) > 1:

            sharpe = (

                np.mean(
                    returns
                )
                /
                np.std(
                    returns
                )

            ) * np.sqrt(
                252
            )

        else:

            sharpe = 0

        max_drawdown = (

            self.calculate_max_drawdown(
                equity
            )

        )

        total_return = (

            (
                balance
                -
                initial_balance
            )
            /
            initial_balance

        )

        return {

            "total_trades":
                total_trades,

            "wins":
                wins,

            "losses":
                losses,

            "win_rate":
                round(
                    win_rate * 100,
                    2
                ),

            "profit_factor":
                round(
                    profit_factor,
                    3
                ),

            "expectancy":
                round(
                    average_profit,
                    2
                ),

            "max_drawdown":
                round(
                    max_drawdown,
                    2
                ),

            "sharpe_ratio":
                round(
                    sharpe,
                    3
                ),

            "total_return":
                round(
                    total_return * 100,
                    2
                )

        }

    def calculate_max_drawdown(
        self,
        equity
    ):

        if not equity:

            return 0

        peak = equity[0]

        max_drawdown = 0

        for value in equity:

            if value > peak:

                peak = value

            drawdown = (

                (
                    peak
                    -
                    value
                )
                /
                peak

            ) * 100

            max_drawdown = max(

                max_drawdown,

                drawdown

            )

        return max_drawdown