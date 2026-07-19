from dataclasses import dataclass


@dataclass
class TradeSetup:

    signal: str

    entry: float

    stop_loss: float

    take_profit: float

    confidence: float

    entry_time: object


class Backtester:

    """
    Replays historical candles to determine
    whether TP or SL is reached first.
    """

    def evaluate_trade(

        self,

        trade: TradeSetup,

        future_candles

    ):

        for candle in future_candles:

            high = candle.high

            low = candle.low

            if trade.signal == "BUY":

                if low <= trade.stop_loss:

                    return {

                        "result": "SL",

                        "exit_price": trade.stop_loss,

                        "exit_time": candle.timestamp

                    }

                if high >= trade.take_profit:

                    return {

                        "result": "TP",

                        "exit_price": trade.take_profit,

                        "exit_time": candle.timestamp

                    }

            else:

                if high >= trade.stop_loss:

                    return {

                        "result": "SL",

                        "exit_price": trade.stop_loss,

                        "exit_time": candle.timestamp

                    }

                if low <= trade.take_profit:

                    return {

                        "result": "TP",

                        "exit_price": trade.take_profit,

                        "exit_time": candle.timestamp

                    }

        return {

            "result": "NONE",

            "exit_price": None,

            "exit_time": None

        }