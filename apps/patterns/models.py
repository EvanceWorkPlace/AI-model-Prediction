from django.db import models
from apps.market.models import CurrencyPair


class CandlestickPattern(models.Model):

    pair = models.ForeignKey(
        CurrencyPair,
        on_delete=models.CASCADE
    )

    timeframe = models.CharField(max_length=10)

    timestamp = models.DateTimeField()

    pattern = models.CharField(max_length=100)

    direction = models.CharField(max_length=20)

    confidence = models.FloatField()

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)