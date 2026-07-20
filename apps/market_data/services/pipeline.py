from market_data.services.candle_service import (

    CandleService

)


class MarketAnalysisPipeline:

    def __init__(self):

        self.candle_service = (

            CandleService()

        )

    def process(

        self,

        pair

    ):

        timeframes = [

            "5m",

            "15m",

            "1h",

            "4h",

            "1d"

        ]

        market_data = {}

        for timeframe in timeframes:

            candles = (

                self.candle_service

                .get_latest(

                    pair,

                    timeframe,

                    500

                )

            )

            market_data[

                timeframe

            ] = candles

        # ==========================================
        # NEXT AI PIPELINE
        # ==========================================

        result = {

            "pair":
                pair,

            "timeframes":
                {

                    timeframe:

                        len(

                            candles

                        )

                    for timeframe,

                    candles

                    in market_data.items()

                }

        }

        return result