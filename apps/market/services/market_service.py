import os
import requests
from django.conf import settings


class MarketService:
    BASE_URL = "https://api.twelvedata.com/time_series"

    def fetch_candles(
        self,
        symbol,
        interval="1h",
        outputsize=100
    ):

        params = {
            "symbol": symbol,
            "interval": interval,
            "outputsize": outputsize,
            "apikey": settings.TWELVE_DATA_API_KEY,
            "format": "JSON"
        }

        response = requests.get(self.BASE_URL, params=params, timeout=15)

        response.raise_for_status()

        return response.json()