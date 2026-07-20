from django.core.management.base import (

    BaseCommand

)

from market_data.services.backfill import (

    HistoricalBackfillService

)


class Command(

    BaseCommand

):

    help = (

        "Backfill historical Forex "
        "market data."

    )

    def add_arguments(

        self,

        parser

    ):

        parser.add_argument(

            "--pair",

            required=True

        )

        parser.add_argument(

            "--timeframe",

            required=True

        )

        parser.add_argument(

            "--start",

            required=True

        )

        parser.add_argument(

            "--end",

            required=False

        )

    def handle(

        self,

        *args,

        **options

    ):

        service = (

            HistoricalBackfillService()

        )

        result = service.backfill(

            pair=options[

                "pair"

            ],

            timeframe=options[

                "timeframe"

            ],

            start_date=options[

                "start"

            ],

            end_date=options.get(

                "end"

            )

        )

        self.stdout.write(

            self.style.SUCCESS(

                str(

                    result

                )

            )

        )