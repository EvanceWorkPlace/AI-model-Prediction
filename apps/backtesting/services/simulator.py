from apps.market.models import PriceHistory

from .backtester import Backtester


class TradeSimulator:

    def __init__(self):

        self.backtester = Backtester()

    def run(

        self,

        trade

    ):

        candles = PriceHistory.objects.filter(

            pair=trade.pair,

            timeframe=trade.timeframe,

            timestamp__gt=trade.entry_time

        ).order_by("timestamp")

        return self.backtester.evaluate_trade(

            trade,

            candles

        )