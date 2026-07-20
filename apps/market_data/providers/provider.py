import requests

from .base import (

    BaseMarketDataProvider

)

from .config import (

    ProviderConfig

)


class TwelveDataProvider(

    BaseMarketDataProvider

):

    TIMEFRAME_MAP = {

        "5m":
            "5min",

        "15m":
            "15min",

        "1h":
            "1h",

        "4h":
            "4h",

        "1d":
            "1day",

    }

    def __init__(self):

        self.api_key = (

            ProviderConfig

            .TWELVE_DATA_API_KEY

        )

        self.base_url = (

            ProviderConfig

            .TWELVE_DATA_BASE_URL

        )

        if not self.api_key:

            raise ValueError(

                "TWELVE_DATA_API_KEY "
                "is not configured."

            )

    def _format_pair(

        self,

        pair

    ):

        return pair.replace(

            "/",

            "/"

        ).upper()

    def _get_interval(

        self,

        timeframe

    ):

        interval = (

            self.TIMEFRAME_MAP

            .get(

                timeframe

            )

        )

        if not interval:

            raise ValueError(

                f"Unsupported timeframe: "
                f"{timeframe}"

            )

        return interval

    def get_candles(

        self,

        pair,

        timeframe,

        limit=500

    ):

        interval = self._get_interval(

            timeframe

        )

        url = (

            f"{self.base_url}"

            "/time_series"

        )

        params = {

            "symbol":
                self._format_pair(

                    pair

                ),

            "interval":
                interval,

            "outputsize":
                limit,

            "apikey":
                self.api_key,

            "format":
                "JSON",

        }

        response = requests.get(

            url,

            params=params,

            timeout=30

        )

        response.raise_for_status()

        data = response.json()

        if "status" in data:

            if data["status"] == "error":

                raise RuntimeError(

                    data.get(

                        "message",

                        "Provider error"

                    )

                )

        return data
    

    def get_historical_candles(

        self,

        pair,

        timeframe,

        start_date=None,

        end_date=None

    ):

        interval = self._get_interval(

            timeframe

        )

        url = (

            f"{self.base_url}"

            "/time_series"

        )

        params = {

            "symbol":
                self._format_pair(

                    pair

                ),

            "interval":
                interval,

            "apikey":
                self.api_key,

            "format":
                "JSON",

        }

        if start_date:

            params["start_date"] = (

                start_date

            )

        if end_date:

            params["end_date"] = (

                end_date

            )

        response = requests.get(

            url,

            params=params,

            timeout=30

        )

        response.raise_for_status()

        data = response.json()

        if data.get(

            "status"

        ) == "error":

            raise RuntimeError(

                data.get(

                    "message",

                    "Provider error"

                )

            )

        return data
    
    def get_latest_price(

        self,

        pair

    ):

        url = (

            f"{self.base_url}"

            "/price"

        )

        params = {

            "symbol":
                self._format_pair(

                    pair

                ),

            "apikey":
                self.api_key,

        }

        response = requests.get(

            url,

            params=params,

            timeout=15

        )

        response.raise_for_status()

        return response.json()