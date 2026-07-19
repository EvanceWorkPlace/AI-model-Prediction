from apps.patterns.services.candlestick_detector import CandlestickDetector


class PatternAgent:

    def __init__(self):

        self.detector = CandlestickDetector()

    def analyze(self, candles):

        return self.detector.detect(candles)