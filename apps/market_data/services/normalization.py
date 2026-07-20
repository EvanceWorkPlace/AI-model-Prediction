from datetime import datetime

from decimal import Decimal


class CandleNormalizer:

    def normalize(

        self,

        raw_candle,

        pair,

        timeframe,

        source="unknown"

    ):

        timestamp = (

            raw_candle.get(

                "datetime"

            )

            or

            raw_candle.get(

                "timestamp"

            )

        )

        if isinstance(

            timestamp,

            str

        ):

            timestamp = (

                datetime

                .fromisoformat(

                    timestamp

                )

            )

        return {

            "pair":
                pair,

            "timeframe":
                timeframe,

            "timestamp":
                timestamp,

            "open":
                Decimal(

                    str(

                        raw_candle[

                            "open"

                        ]

                    )

                ),

            "high":
                Decimal(

                    str(

                        raw_candle[

                            "high"

                        ]

                    )

                ),

            "low":
                Decimal(

                    str(

                        raw_candle[

                            "low"

                        ]

                    )

                ),

            "close":
                Decimal(

                    str(

                        raw_candle[

                            "close"

                        ]

                    )

                ),

            "volume":
                Decimal(

                    str(

                        raw_candle.get(

                            "volume",

                            0

                        )

                    )

                ),

            "source":
                source,

        }