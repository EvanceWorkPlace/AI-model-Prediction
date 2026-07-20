class TwelveDataParser:

    @staticmethod
    def parse(

        response

    ):

        values = (

            response.get(

                "values",

                []

            )

        )

        return values
    
raw_data = provider.get_candles(

    "USD/ZAR",

    "15m",

    500

)

candles = (

    TwelveDataParser

    .parse(

        raw_data

    )

)
