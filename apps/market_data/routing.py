from django.urls import re_path

from .consumers import (

    MarketDataConsumer

)


websocket_urlpatterns = [

    re_path(

        r"ws/market/(?P<pair>[A-Z]{3}/[A-Z]{3})/"
        r"(?P<timeframe>5m|15m|1h|4h|1d)/$",

        MarketDataConsumer.as_asgi()

    ),

]