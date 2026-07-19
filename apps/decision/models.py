from django.db import models
from apps.market.models import CurrencyPair


class Decision(models.Model):

    SIGNALS = [
        ("BUY", "BUY"),
        ("SELL", "SELL"),
        ("WAIT", "WAIT"),
    ]

    pair = models.ForeignKey(
        CurrencyPair,
        on_delete=models.CASCADE
    )

    signal = models.CharField(
        max_length=10,
        choices=SIGNALS
    )

    confidence = models.FloatField()

    probability = models.FloatField()

    risk = models.CharField(max_length=20)

    timeframe = models.CharField(max_length=20)

    entry = models.FloatField()

    stop_loss = models.FloatField()

    take_profit = models.FloatField()

    holding_time = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)