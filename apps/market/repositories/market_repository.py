from apps.market.models import CurrencyPair
from apps.market.models import PriceHistory


class MarketRepository:

    @staticmethod
    def get_pair(symbol):

        return CurrencyPair.objects.get(symbol=symbol)

    @staticmethod
    def save_price(price):

        PriceHistory.objects.create(**price)