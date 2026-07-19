class DecisionAgent:

    def __init__(self):

        self.engine = ConfidenceEngine()

        self.trade_planner = TradePlanner()

    def analyze(self, context):

        confidence = self.engine.calculate(context)

        trade = self.trade_planner.create(
            context,
            confidence
        )

        return trade