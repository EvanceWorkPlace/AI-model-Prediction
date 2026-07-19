from apps.smart_money.services.bos import BreakOfStructure
from apps.smart_money.services.fair_value_gap import FairValueGap


class SmartMoneyAgent:

    def __init__(self):

        self.bos = BreakOfStructure()

        self.fvg = FairValueGap()

    def analyze(self, candles):

        return {

            "bos": self.bos.detect(candles),

            "fvg": self.fvg.detect(candles)

        }