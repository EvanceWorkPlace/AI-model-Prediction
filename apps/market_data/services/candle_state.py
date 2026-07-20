from datetime import datetime, timezone


TIMEFRAME_SECONDS = {

    "5m":
        300,

    "15m":
        900,

    "1h":
        3600,

    "4h":
        14400,

    "1d":
        86400,

}


class CandleStateService:

    def is_closed(

        self,

        timestamp,

        timeframe

    ):

        seconds = TIMEFRAME_SECONDS.get(

            timeframe

        )

        if not seconds:

            return False

        now = datetime.now(

            timezone.utc

        )

        elapsed = (

            now.timestamp()

            -

            timestamp.timestamp()

        )

        return elapsed >= seconds