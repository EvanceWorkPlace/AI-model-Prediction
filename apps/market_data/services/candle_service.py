from market_data.models import Candle


class CandleService:

    def get_latest(

        self,

        pair,

        timeframe,

        limit=200

    ):

        candles = (

            Candle.objects

            .filter(

                pair=pair,

                timeframe=timeframe,

                is_closed=True

            )

            .order_by(

                "-timestamp"

            )[:limit]

        )

        return list(

            reversed(

                candles

            )

        )


