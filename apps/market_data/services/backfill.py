from market_data.providers.factory import (

    get_market_data_provider

)

from market_data.providers.parsers import (

    TwelveDataParser

)

from .normalization import (

    CandleNormalizer

)

from .validation import (

    CandleValidationService

)

from market_data.models import Candle


class HistoricalBackfillService:

    def __init__(self):

        self.provider = (

            get_market_data_provider()

        )

        self.normalizer = (

            CandleNormalizer()

        )

        self.validator = (

            CandleValidationService()

        )

    def backfill(

        self,

        pair,

        timeframe,

        start_date,

        end_date=None

    ):

        response = (

            self.provider

            .get_historical_candles(

                pair,

                timeframe,

                start_date,

                end_date

            )

        )

        raw_candles = (

            TwelveDataParser

            .parse(

                response

            )

        )

        saved = 0

        rejected = 0

        for raw in raw_candles:

            candle = (

                self.normalizer

                .normalize(

                    raw,

                    pair,

                    timeframe,

                    source=(

                        "twelvedata"

                    )

                )

            )

            validation = (

                self.validator

                .validate(

                    candle

                )

            )

            if not validation[

                "valid"

            ]:

                rejected += 1

                continue

            _, created = (

                Candle.objects

                .update_or_create(

                    pair=pair,

                    timeframe=timeframe,

                    timestamp=(

                        candle[

                            "timestamp"

                        ]

                    ),

                    defaults={

                        "open":

                            candle[

                                "open"

                            ],

                        "high":

                            candle[

                                "high"

                            ],

                        "low":

                            candle[

                                "low"

                            ],

                        "close":

                            candle[

                                "close"

                            ],

                        "volume":

                            candle[

                                "volume"

                            ],

                        "source":

                            candle[

                                "source"

                            ],

                    }

                )

            )

            if created:

                saved += 1

        return {

            "saved":
                saved,

            "rejected":
                rejected,

            "total":
                len(

                    raw_candles

                )

        }