class ConfidenceEngine:

    def calculate(self, context):

        score = 0

        if context.market_trend == "Bullish":
            score += 10

        if context.ema_alignment:
            score += 15

        if context.macd_signal == "Bullish":
            score += 10

        if context.rsi < 70:
            score += 10

        if context.pattern == "Bullish Engulfing":
            score += 15

        if context.bos:
            score += 25

        if context.news == "Low":
            score += 10

        if context.risk == "Low":
            score += 5

        return score