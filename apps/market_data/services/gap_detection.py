from datetime import timedelta


TIMEFRAME_MINUTES = {

    "5m":
        5,

    "15m":
        15,

    "1h":
        60,

    "4h":
        240,

    "1d":
        1440,

}


class CandleGapDetector:

    def detect(

        self,

        candles,

        timeframe

    ):

        if len(candles) < 2:

            return []

        minutes = TIMEFRAME_MINUTES.get(

            timeframe

        )

        if not minutes:

            return []

        expected_delta = timedelta(

            minutes=minutes

        )

        gaps = []

        for index in range(

            1,

            len(candles)

        ):

            previous = candles[

                index - 1

            ].timestamp

            current = candles[

                index

            ].timestamp

            difference = (

                current

                -

                previous

            )

            if difference > expected_delta:

                gaps.append(

                    {

                        "from":
                            previous,

                        "to":
                            current,

                        "missing_duration":
                            difference

                    }

                )

        return gaps