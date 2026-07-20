from django.db import transaction

from market_data.models import Candle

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


class CandleIngestionService:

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

    @transaction.atomic
    def ingest(

        self,

        pair,

        timeframe,

        limit=500

    ):

        response = (

            self.provider

            .get_candles(

                pair,

                timeframe,

                limit

            )

        )

        raw_candles = (

            TwelveDataParser

            .parse(

                response

            )

        )

        saved = 0

        updated = 0

        rejected = 0

        errors = []

        for raw_candle in raw_candles:

            try:

                candle = (

                    self.normalizer

                    .normalize(

                        raw_candle,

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

                    errors.extend(

                        validation[

                            "errors"

                        ]

                    )

                    continue

                obj, created = (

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

                else:

                    updated += 1

            except Exception as exc:

                rejected += 1

                errors.append(

                    str(

                        exc

                    )

                )

        return {

            "saved":
                saved,

            "updated":
                updated,

            "rejected":
                rejected,

            "total":
                len(

                    raw_candles

                ),

            "errors":
                errors[:20]

        }