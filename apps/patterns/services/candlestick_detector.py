class CandlestickDetector:

    def detect(self, candles):

        patterns = []

        patterns.extend(self.detect_doji(candles))

        patterns.extend(self.detect_hammer(candles))

        patterns.extend(self.detect_engulfing(candles))

        return patterns
    
    def detect_doji(self, candles):

        patterns = []

        for candle in candles:

            body = abs(candle["open"] - candle["close"])

            wick = candle["high"] - candle["low"]

            if wick == 0:
                continue

            if body / wick < 0.10:

                patterns.append({

                    "pattern": "Doji",

                    "direction": "Neutral",

                    "confidence": 90

                })

        return patterns
    
    def detect_engulfing(self, candles):

        patterns = []

        for i in range(1, len(candles)):

            prev = candles[i - 1]

            curr = candles[i]

            if (

                prev["close"] < prev["open"]

                and

                curr["close"] > curr["open"]

                and

                curr["close"] > prev["open"]

                and

                curr["open"] < prev["close"]

            ):

                patterns.append({

                    "pattern": "Bullish Engulfing",

                    "direction": "Bullish",

                    "confidence": 94

                })

        return patterns