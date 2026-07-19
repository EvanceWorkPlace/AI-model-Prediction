import pandas as pd

from ta.trend import EMAIndicator
from ta.momentum import RSIIndicator
from ta.trend import MACD
from ta.volatility import BollingerBands
from ta.volatility import AverageTrueRange


class IndicatorService:

    def calculate(self, candles):

        df = pd.DataFrame(candles)

        df["close"] = df["close"].astype(float)
        df["high"] = df["high"].astype(float)
        df["low"] = df["low"].astype(float)

        df["ema20"] = EMAIndicator(
            df["close"],
            window=20
        ).ema_indicator()

        df["ema50"] = EMAIndicator(
            df["close"],
            window=50
        ).ema_indicator()

        df["ema200"] = EMAIndicator(
            df["close"],
            window=200
        ).ema_indicator()

        df["rsi"] = RSIIndicator(
            df["close"]
        ).rsi()

        macd = MACD(df["close"])

        df["macd"] = macd.macd()

        df["macd_signal"] = macd.macd_signal()

        atr = AverageTrueRange(
            df["high"],
            df["low"],
            df["close"]
        )

        df["atr"] = atr.average_true_range()

        bb = BollingerBands(df["close"])

        df["bb_upper"] = bb.bollinger_hband()

        df["bb_middle"] = bb.bollinger_mavg()

        df["bb_lower"] = bb.bollinger_lband()

        return df
    # df = agent.analyze(pair)

    # latest = df.iloc[-1]

    # print(latest["rsi"])
    # print(latest["ema20"])
              
                