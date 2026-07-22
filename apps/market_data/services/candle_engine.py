from datetime import timedelta

from django.utils import timezone

from market_data.models import Candle


TIMEFRAME_MINUTES = {

    "5m": 5,

    "15m": 15,

    "1h": 60,

    "4h": 240,

    "1d": 1440,

}


class CandleEngine:

    def get_candle_start(

        self,

        timestamp,

        timeframe

    ):

        minutes = (

            TIMEFRAME_MINUTES.get(

                timeframe

            )

        )

        if not minutes:

            raise ValueError(

                f"Unsupported timeframe: "
                f"{timeframe}"

            )

        total_minutes = (

            timestamp.hour * 60

            +

            timestamp.minute

        )

        bucket = (

            total_minutes

            // minutes

        ) * minutes

        start_hour = (

            bucket // 60

        )

        start_minute = (

            bucket % 60

        )

        return timestamp.replace(

            hour=start_hour,

            minute=start_minute,

            second=0,

            microsecond=0

        )

    def get_candle_end(

        self,

        timestamp,

        timeframe

    ):

        start = self.get_candle_start(

            timestamp,

            timeframe

        )

        minutes = (

            TIMEFRAME_MINUTES[

                timeframe

            ]

        )

        return (

            start

            +

            timedelta(

                minutes=minutes

            )

        )

    def is_closed(

        self,

        timestamp,

        timeframe

    ):

        candle_end = (

            self.get_candle_end(

                timestamp,

                timeframe

            )

        )

        return (

            timezone.now()

            >=

            candle_end

        )
    
    def update_candle(

        self,

        pair,

        timeframe,

        price,

        timestamp

    ):

        candle_timestamp = (

            self.get_candle_start(

                timestamp,

                timeframe

            )

        )

        candle, created = (

            Candle.objects

            .get_or_create(

                pair=pair,

                timeframe=timeframe,

                timestamp=(
                    candle_timestamp
                ),

                defaults={

                    "open":
                        price,

                    "high":
                        price,

                    "low":
                        price,

                    "close":
                        price,

                    "is_closed":
                        False,

                    "source":
                        "realtime",

                }

            )

        )

        if not created:

            candle.high = max(

                candle.high,

                price

            )

            candle.low = min(

                candle.low,

                price

            )

            candle.close = price

        candle.is_closed = (

            self.is_closed(

                candle_timestamp,

                timeframe

            )

        )

        candle.save()

        return candle