import pandas as pd
import numpy as np


class FeatureEngineeringService:

    """
    Converts raw historical market data
    into machine learning features.
    """

    def create_features(self, dataframe):

        df = dataframe.copy()

        # Ensure chronological order
        df = df.sort_values(
            "timestamp"
        ).reset_index(drop=True)

        # ------------------------------------------------
        # PRICE FEATURES
        # ------------------------------------------------

        df["return_1"] = (
            df["close"]
            .pct_change(1)
        )

        df["return_3"] = (
            df["close"]
            .pct_change(3)
        )

        df["return_5"] = (
            df["close"]
            .pct_change(5)
        )

        # ------------------------------------------------
        # EMA FEATURES
        # ------------------------------------------------

        df["ema20_distance"] = (
            df["close"] - df["ema20"]
        ) / df["ema20"]

        df["ema50_distance"] = (
            df["close"] - df["ema50"]
        ) / df["ema50"]

        df["ema200_distance"] = (
            df["close"] - df["ema200"]
        ) / df["ema200"]

        # EMA trend

        df["ema20_above_ema50"] = (
            df["ema20"] > df["ema50"]
        ).astype(int)

        df["ema50_above_ema200"] = (
            df["ema50"] > df["ema200"]
        ).astype(int)

        # ------------------------------------------------
        # RSI
        # ------------------------------------------------

        df["rsi_normalized"] = (
            df["rsi"] / 100
        )

        df["rsi_overbought"] = (
            df["rsi"] >= 70
        ).astype(int)

        df["rsi_oversold"] = (
            df["rsi"] <= 30
        ).astype(int)

        # ------------------------------------------------
        # MACD
        # ------------------------------------------------

        df["macd_difference"] = (
            df["macd"]
            - df["macd_signal"]
        )

        df["macd_bullish"] = (
            df["macd_difference"] > 0
        ).astype(int)

        # ------------------------------------------------
        # ATR / VOLATILITY
        # ------------------------------------------------

        df["atr_percent"] = (
            df["atr"]
            / df["close"]
        )

        # ------------------------------------------------
        # BOLLINGER BANDS
        # ------------------------------------------------

        df["bb_width"] = (
            df["bb_upper"]
            - df["bb_lower"]
        ) / df["bb_middle"]

        df["bb_position"] = (

            df["close"]
            - df["bb_lower"]

        ) / (

            df["bb_upper"]
            - df["bb_lower"]

        )

        # ------------------------------------------------
        # CANDLE FEATURES
        # ------------------------------------------------

        df["body_size"] = abs(
            df["close"]
            - df["open"]
        )

        df["candle_range"] = (
            df["high"]
            - df["low"]
        )

        df["body_ratio"] = (

            df["body_size"]

            /

            df["candle_range"].replace(
                0,
                np.nan
            )

        )

        # ------------------------------------------------
        # TIME FEATURES
        # ------------------------------------------------

        df["hour"] = (
            pd.to_datetime(
                df["timestamp"]
            ).dt.hour
        )

        df["day_of_week"] = (
            pd.to_datetime(
                df["timestamp"]
            ).dt.dayofweek
        )

        # ------------------------------------------------
        # REMOVE INVALID ROWS
        # ------------------------------------------------

        df = df.replace(
            [np.inf, -np.inf],
            np.nan
        )

        return df