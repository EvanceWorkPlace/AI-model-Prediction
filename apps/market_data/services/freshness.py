from datetime import datetime, timezone


class MarketDataFreshness:

    def calculate(

        self,

        latest_timestamp

    ):

        now = datetime.now(

            timezone.utc

        )

        age_seconds = (

            now

            -

            latest_timestamp

        ).total_seconds()

        age_minutes = (

            age_seconds / 60

        )

        if age_minutes <= 10:

            status = "FRESH"

        elif age_minutes <= 30:

            status = "WARNING"

        else:

            status = "STALE"

        return {

            "age_minutes":
                round(

                    age_minutes,

                    2

                ),

            "status":
                status

        }