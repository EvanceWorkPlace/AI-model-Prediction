from dataclasses import dataclass
from datetime import time


@dataclass
class ForexSession:

    name: str

    start_hour_utc: int

    end_hour_utc: int

    description: str


FOREX_SESSIONS = [

    ForexSession(

        name="Sydney",

        start_hour_utc=22,

        end_hour_utc=7,

        description=(
            "Asian-Pacific trading session."
        )

    ),

    ForexSession(

        name="Tokyo",

        start_hour_utc=0,

        end_hour_utc=9,

        description=(
            "Asian trading session."
        )

    ),

    ForexSession(

        name="London",

        start_hour_utc=8,

        end_hour_utc=17,

        description=(
            "European trading session."
        )

    ),

    ForexSession(

        name="New York",

        start_hour_utc=13,

        end_hour_utc=22,

        description=(
            "North American trading session."
        )

    )

]