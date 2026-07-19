class BreakOfStructure:

    def detect(self, candles):

        if len(candles) < 5:
            return None

        last = candles[-1]
        previous = candles[-2]

        if last["high"] > previous["high"]:

            return {
                "bos": True,
                "trend": "Bullish"
            }

        if last["low"] < previous["low"]:

            return {
                "bos": True,
                "trend": "Bearish"
            }

        return {
            "bos": False
        }
    
class FairValueGap:

    def detect(self, candles):

        gaps = []

        for i in range(2, len(candles)):

            first = candles[i-2]
            third = candles[i]

            if third["low"] > first["high"]:

                gaps.append({

                    "type":"Bullish",

                    "gap":third["low"]-first["high"]

                })

        return gaps