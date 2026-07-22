from django.db import models



class Candle(models.Model):

    pair = models.CharField(
        max_length=20
    )

    timeframe = models.CharField(
        max_length=10
    )

    timestamp = models.DateTimeField()

    open = models.DecimalField(
        max_digits=20,
        decimal_places=8
    )

    high = models.DecimalField(
        max_digits=20,
        decimal_places=8
    )

    low = models.DecimalField(
        max_digits=20,
        decimal_places=8
    )

    close = models.DecimalField(
        max_digits=20,
        decimal_places=8
    )

    volume = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        default=0
    )

    source = models.CharField(
        max_length=50,
        default="unknown"
    )

    is_closed = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        constraints = [

            models.UniqueConstraint(

                fields=[
                    "pair",
                    "timeframe",
                    "timestamp"
                ],

                name=(
                    "unique_candle"
                )

            )

        ]

        indexes = [

            models.Index(

                fields=[
                    "pair",
                    "timeframe",
                    "-timestamp"
                ]

            )

        ]

        ordering = [
            "-timestamp"
        ]

# class Candle(models.Model):

#     TIMEFRAME_CHOICES = [

#         ("5m", "5 Minutes"),

#         ("15m", "15 Minutes"),

#         ("1h", "1 Hour"),

#         ("4h", "4 Hours"),

#         ("1d", "1 Day"),

#     ]

#     pair = models.CharField(

#         max_length=20,

#         db_index=True

#     )

#     timeframe = models.CharField(

#         max_length=10,

#         choices=TIMEFRAME_CHOICES,

#         db_index=True

#     )

#     timestamp = models.DateTimeField(

#         db_index=True

#     )

#     open = models.DecimalField(

#         max_digits=20,

#         decimal_places=8

#     )

#     high = models.DecimalField(

#         max_digits=20,

#         decimal_places=8

#     )

#     low = models.DecimalField(

#         max_digits=20,

#         decimal_places=8

#     )

#     close = models.DecimalField(

#         max_digits=20,

#         decimal_places=8

#     )

#     volume = models.DecimalField(

#         max_digits=30,

#         decimal_places=8,

#         default=0

#     )

#     source = models.CharField(

#         max_length=50,

#         default="unknown"

#     )

#     is_closed = models.BooleanField(

#         default=True

#     )

#     created_at = models.DateTimeField(

#         auto_now_add=True

#     )

#     updated_at = models.DateTimeField(

#         auto_now=True

#     )

#     class Meta:

#         constraints = [

#             models.UniqueConstraint(

#                 fields=[

#                     "pair",

#                     "timeframe",

#                     "timestamp",

#                 ],

#                 name=(

#                     "unique_pair_timeframe_timestamp"

#                 )

#             )

#         ]

#         ordering = [

#             "-timestamp"

#         ]

#     def __str__(self):

#         return (

#             f"{self.pair} "

#             f"{self.timeframe} "

#             f"{self.timestamp}"

#         )
    
class CandleQuality(models.Model):

    pair = models.CharField(

        max_length=20

    )

    timeframe = models.CharField(

        max_length=10

    )

    checked_at = models.DateTimeField(

        auto_now_add=True

    )

    total_candles = models.IntegerField(

        default=0

    )

    valid_candles = models.IntegerField(

        default=0

    )

    invalid_candles = models.IntegerField(

        default=0

    )

    missing_candles = models.IntegerField(

        default=0

    )

    duplicate_candles = models.IntegerField(

        default=0

    )

    quality_score = models.FloatField(

        default=0

    )

    status = models.CharField(

        max_length=30,

        default="UNKNOWN"

    )

    def __str__(self):

        return (

            f"{self.pair} "

            f"{self.timeframe} "

            f"{self.quality_score}"

        )
    

class Meta:

    constraints = [

        models.UniqueConstraint(

            fields=[

                "pair",

                "timeframe",

                "timestamp",

            ],

            name=(

                "unique_pair_timeframe_timestamp"

            )

        )

    ]

    indexes = [

        models.Index(

            fields=[

                "pair",

                "timeframe",

                "-timestamp"

            ]

        ),

        models.Index(

            fields=[

                "timeframe",

                "-timestamp"

            ]

        ),

    ]

    ordering = [

        "-timestamp"

    ]