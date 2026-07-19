from datetime import timezone

from zoneinfo import ZoneInfo


class TimezoneService:

    SAST = ZoneInfo(

        "Africa/Johannesburg"

    )

    def to_sast(

        self,

        datetime_value

    ):

        return (

            datetime_value

            .astimezone(

                self.SAST

            )

        )

    def format_sast(

        self,

        datetime_value

    ):

        sast_time = (

            self.to_sast(

                datetime_value

            )

        )

        return sast_time.strftime(

            "%Y-%m-%d %H:%M:%S"

        )