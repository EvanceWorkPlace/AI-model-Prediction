import os

import pandas as pd

from django.conf import settings

from apps.backtesting.models import (
    BacktestResult
)

from .feature_engineering import (
    FeatureEngineeringService
)

from .dataset_validator import (
    DatasetValidator
)


class DatasetBuilder:

    def __init__(self):

        self.feature_engineering = (
            FeatureEngineeringService()
        )

        self.validator = (
            DatasetValidator()
        )

    def build(
        self,
        pair,
        timeframe
    ):

        trades = (

            BacktestResult.objects

            .filter(

                pair__symbol=pair,

                timeframe=timeframe

            )

            .exclude(

                result="NONE"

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

                "close":
                    trade.entry_price,

                "ema20":
                    0,

                "ema50":
                    0,

                "ema200":
                    0,

                "rsi":
                    50,

                "macd":
                    0,

                "macd_signal":
                    0,

                "atr":
                    0,

                "bb_upper":
                    trade.take_profit,

                "bb_middle":
                    trade.entry_price,

                "bb_lower":
                    trade.stop_loss,

                "label":
                    1
                    if trade.result == "TP"
                    else 0

            })

        dataframe = pd.DataFrame(
            rows
        )

        if dataframe.empty:

            raise ValueError(
                "No backtest results found."
            )

        dataframe = (

            self.feature_engineering

            .create_features(
                dataframe
            )

        )

        valid, errors = (

            self.validator

            .validate(
                dataframe
            )

        )

        if not valid:

            raise ValueError(
                "; ".join(errors)
            )

        return dataframe