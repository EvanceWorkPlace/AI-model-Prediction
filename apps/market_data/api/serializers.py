from rest_framework import serializers

from apps.market_data.models import Candle


class CandleSerializer(

    serializers.ModelSerializer

):

    class Meta:

        model = Candle

        fields = [

            "pair",

            "timeframe",

            "timestamp",

            "open",

            "high",

            "low",

            "close",

            "volume",

            "is_closed",

        ]