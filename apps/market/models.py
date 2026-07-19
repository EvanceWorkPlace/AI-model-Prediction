from django.db import models


class CurrencyPair(models.Model):

    symbol = models.CharField(max_length=20, unique=True)

    base_currency = models.CharField(max_length=10)

    quote_currency = models.CharField(max_length=10)

    active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.symbol


class PriceHistory(models.Model):

    pair = models.ForeignKey(
        CurrencyPair,
        on_delete=models.CASCADE
    )

    timeframe = models.CharField(max_length=10)

    timestamp = models.DateTimeField()

    open = models.FloatField()

    high = models.FloatField()

    low = models.FloatField()

    close = models.FloatField()

    volume = models.FloatField()

    class Meta:

        ordering = ['timestamp']