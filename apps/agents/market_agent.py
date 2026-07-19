from apps.market.services.market_service import MarketService
from apps.market.repositories.market_repository import MarketRepository


class MarketAgent:

    def __init__(self):

        self.service = MarketService()

        self.repository = MarketRepository()

    def update_market(
        self,
        symbol,
        interval="1h"
    ):

        data = self.service.fetch_candles(symbol, interval)

        return data