from django.db import models


class PairSessionPerformance(

    models.Model

):

    pair = models.CharField(

        max_length=20

    )

    timeframe = models.CharField(

        max_length=10

    )

    session = models.CharField(

        max_length=30

    )

    total_trades = models.PositiveIntegerField(

        default=0

    )

    winning_trades = models.PositiveIntegerField(

        default=0

    )

    losing_trades = models.PositiveIntegerField(

        default=0

    )

    win_rate = models.FloatField(

        default=0

    )

    profit_factor = models.FloatField(

        default=0

    )

    average_profit = models.FloatField(

        default=0

    )

    average_duration_minutes = models.FloatField(

        default=0

    )

    median_duration_minutes = models.FloatField(

        default=0

    )

    updated_at = models.DateTimeField(

        auto_now=True

    )

    class Meta:

        unique_together = (

            "pair",

            "timeframe",

            "session"

        )

    def __str__(self):

        return (

            f"{self.pair} - "
            f"{self.timeframe} - "
            f"{self.session}"

        )