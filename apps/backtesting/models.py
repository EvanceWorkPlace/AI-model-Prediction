from django.db import models


class BacktestResult(models.Model):

    SIGNALS = [
        ("BUY", "BUY"),
        ("SELL", "SELL"),
        ("WAIT", "WAIT"),
    ]

    RESULTS = [
        ("TP", "Take Profit"),
        ("SL", "Stop Loss"),
        ("TIMEOUT", "Timeout"),
        ("NONE", "Neither"),
    ]

    # =====================================================
    # TRADE INFORMATION
    # =====================================================

    pair = models.ForeignKey(
        "market.CurrencyPair",
        on_delete=models.CASCADE
    )

    timeframe = models.CharField(
        max_length=10
    )

    signal = models.CharField(
        max_length=10,
        choices=SIGNALS
    )

    # =====================================================
    # ENTRY INFORMATION
    # =====================================================

    entry_price = models.FloatField()

    stop_loss = models.FloatField()

    take_profit = models.FloatField()

    entry_time = models.DateTimeField()

    # =====================================================
    # EXIT INFORMATION
    # =====================================================

    exit_price = models.FloatField(
        null=True,
        blank=True
    )

    exit_time = models.DateTimeField(
        null=True,
        blank=True
    )

    result = models.CharField(
        max_length=20,
        choices=RESULTS,
        default="NONE"
    )

    profit = models.FloatField(
        default=0
    )

    # =====================================================
    # DECISION ENGINE
    # =====================================================

    rule_confidence = models.FloatField(
        default=0
    )

    ml_probability = models.FloatField(
        null=True,
        blank=True
    )

    final_confidence = models.FloatField(
        default=0
    )

    # =====================================================
    # TECHNICAL INDICATORS
    # =====================================================

    ema20 = models.FloatField(
        null=True,
        blank=True
    )

    ema50 = models.FloatField(
        null=True,
        blank=True
    )

    ema200 = models.FloatField(
        null=True,
        blank=True
    )

    rsi = models.FloatField(
        null=True,
        blank=True
    )

    macd = models.FloatField(
        null=True,
        blank=True
    )

    macd_signal = models.FloatField(
        null=True,
        blank=True
    )

    atr = models.FloatField(
        null=True,
        blank=True
    )

    bb_upper = models.FloatField(
        null=True,
        blank=True
    )

    bb_middle = models.FloatField(
        null=True,
        blank=True
    )

    bb_lower = models.FloatField(
        null=True,
        blank=True
    )

    # =====================================================
    # PRICE ACTION
    # =====================================================

    pattern = models.CharField(
        max_length=100,
        blank=True
    )

    pattern_confidence = models.FloatField(
        default=0
    )

    # =====================================================
    # SMART MONEY CONCEPTS
    # =====================================================

    bos = models.BooleanField(
        default=False
    )

    choch = models.BooleanField(
        default=False
    )

    liquidity_sweep = models.BooleanField(
        default=False
    )

    fair_value_gap = models.BooleanField(
        default=False
    )

    order_block = models.CharField(
        max_length=50,
        blank=True
    )

    # =====================================================
    # MARKET CONTEXT
    # =====================================================

    market_trend = models.CharField(
        max_length=30,
        blank=True
    )

    trading_session = models.CharField(
        max_length=30,
        blank=True
    )

    volatility = models.CharField(
        max_length=30,
        blank=True
    )

    # =====================================================
    # NEWS CONTEXT
    # =====================================================

    news_impact = models.CharField(
        max_length=30,
        blank=True
    )

    # =====================================================
    # METADATA
    # =====================================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "-entry_time"
        ]

    def __str__(self):

        return (
            f"{self.pair} "
            f"{self.signal} "
            f"{self.result}"
        )