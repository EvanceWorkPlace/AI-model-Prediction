from django.db import models
from apps.market.models import CurrencyPair


class Indicator(models.Model):

    pair = models.ForeignKey(
        CurrencyPair,
        on_delete=models.CASCADE
    )

    timeframe = models.CharField(max_length=10)

    timestamp = models.DateTimeField()

    ema20 = models.FloatField()

    ema50 = models.FloatField()

    ema200 = models.FloatField()

    rsi = models.FloatField()

    macd = models.FloatField()

    macd_signal = models.FloatField()

    atr = models.FloatField()

    bb_upper = models.FloatField()

    bb_middle = models.FloatField()

    bb_lower = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["timestamp"]
        indexes = [
            models.Index(fields=["pair", "timeframe", "timestamp"]),
        ]