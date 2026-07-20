from django.urls import (

    re_path

)

from .consumers import (

    MarketDataConsumer

)


websocket_urlpatterns = [

    re_path(

        r"ws/market/(?P<pair>[^/]+)/(?P<timeframe>[^/]+)/$",

        MarketDataConsumer.as_asgi()

    ),

]