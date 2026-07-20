from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework import status

from apps.market_data.services.candle_service import (

    CandleService

)

from .serializers import (

    CandleSerializer

)


class CandleListView(

    APIView

):

    def get(

        self,

        request

    ):

        pair = request.query_params.get(

            "pair",

            "USD/ZAR"

        )

        timeframe = request.query_params.get(

            "timeframe",

            "15m"

        )

        try:

            limit = int(

                request.query_params.get(

                    "limit",

                    200

                )

            )

        except ValueError:

            limit = 200

        service = CandleService()

        candles = service.get_latest(

            pair,

            timeframe,

            limit

        )

        serializer = CandleSerializer(

            candles,

            many=True

        )

        return Response(

            {

                "pair":
                    pair,

                "timeframe":
                    timeframe,

                "count":
                    len(

                        candles

                    ),

                "candles":
                    serializer.data

            },

            status=status.HTTP_200_OK

        )