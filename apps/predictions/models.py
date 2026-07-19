from django.db import models
from backend.apps.market.models import CurrencyPair


class Prediction(models.Model):

    SIGNALS = (

        ('BUY','BUY'),

        ('SELL','SELL'),

        ('WAIT','WAIT')

    )

    pair = models.ForeignKey(

        CurrencyPair,

        on_delete=models.CASCADE

    )

    signal = models.CharField(

        max_length=10,

        choices=SIGNALS

    )

    confidence = models.FloatField()

    timeframe = models.CharField(max_length=20)

    entry_price = models.FloatField()

    stop_loss = models.FloatField()

    take_profit = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)