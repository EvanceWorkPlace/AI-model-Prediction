import pandas as pd

from apps.backtesting.models import (
    BacktestResult
)


class DatasetBuilder:

    def build(
        self,
        pair,
        timeframe
    ):

        trades = (

            BacktestResult.objects

            .filter(

                pair__symbol=pair,

                timeframe=timeframe,

                result__in=[
                    "TP",
                    "SL"
                ]

            )

            .order_by(
                "entry_time"
            )

        )

        rows = []

        for trade in trades:

            rows.append({

                "timestamp":
                    trade.entry_time,

                "ema20":
                    trade.ema20,

                "ema50":
                    trade.ema50,

                "ema200":
                    trade.ema200,

                "rsi":
                    trade.rsi,

                "macd":
                    trade.macd,

                "macd_signal":
                    trade.macd_signal,

                "atr":
                    trade.atr,

                "bb_upper":
                    trade.bb_upper,

                "bb_middle":
                    trade.bb_middle,

                "bb_lower":
                    trade.bb_lower,

                "pattern":
                    trade.pattern,

                "pattern_confidence":
                    trade.pattern_confidence,

                "bos":
                    int(trade.bos),

                "choch":
                    int(trade.choch),

                "liquidity_sweep":
                    int(
                        trade.liquidity_sweep
                    ),

                "fair_value_gap":
                    int(
                        trade.fair_value_gap
                    ),

                "order_block":
                    trade.order_block,

                "market_trend":
                    trade.market_trend,

                "trading_session":
                    trade.trading_session,

                "volatility":
                    trade.volatility,

                "news_impact":
                    trade.news_impact,

                "label":
                    1
                    if trade.result == "TP"
                    else 0

            })

        return pd.DataFrame(
            rows
        )