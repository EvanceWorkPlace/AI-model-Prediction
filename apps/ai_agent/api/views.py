from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework import status


class OpportunityScannerView(

    APIView

):

    def get(

        self,

        request

    ):

        # Temporary test data.
        # Replace with actual market scanner.

        opportunities = [

            {

                "rank": 1,

                "pair":
                    "USD/ZAR",

                "direction":
                    "BUY",

                "score":
                    87,

                "label":
                    "STRONG_OPPORTUNITY"

            },

            {

                "rank": 2,

                "pair":
                    "EUR/USD",

                "direction":
                    "BUY",

                "score":
                    83,

                "label":
                    "STRONG_OPPORTUNITY"

            }

        ]

        return Response(

            {

                "success":
                    True,

                "count":
                    len(

                        opportunities

                    ),

                "opportunities":
                    opportunities

            },

            status=status.HTTP_200_OK

        )