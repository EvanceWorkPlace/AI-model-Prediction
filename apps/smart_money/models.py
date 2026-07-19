from django.db import models
from apps.market.models import CurrencyPair


class MarketStructure(models.Model):

    pair = models.ForeignKey(
        CurrencyPair,
        on_delete=models.CASCADE
    )

    timeframe = models.CharField(max_length=10)

    timestamp = models.DateTimeField()

    trend = models.CharField(max_length=20)

    bos = models.BooleanField(default=False)

    choch = models.BooleanField(default=False)

    liquidity_sweep = models.BooleanField(default=False)

    order_block = models.CharField(max_length=30, blank=True)

    fair_value_gap = models.BooleanField(default=False)

    confidence = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)