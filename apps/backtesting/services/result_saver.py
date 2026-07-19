from apps.backtesting.models import (
    BacktestResult
)


class ResultSaver:

    def save(
        self,
        trade,
        snapshot,
        result
    ):

        return BacktestResult.objects.create(

            # ======================================
            # TRADE
            # ======================================

            pair=trade.pair,

            timeframe=trade.timeframe,

            signal=trade.signal,

            entry_price=trade.entry,

            stop_loss=trade.stop_loss,

            take_profit=trade.take_profit,

            entry_time=trade.entry_time,

            # ======================================
            # RESULT
            # ======================================

            exit_price=result.get(
                "exit_price"
            ),

            exit_time=result.get(
                "exit_time"
            ),

            result=result.get(
                "result",
                "NONE"
            ),

            profit=result.get(
                "profit",
                0
            ),

            # ======================================
            # CONFIDENCE
            # ======================================

            rule_confidence=(
                trade.confidence
            ),

            # ======================================
            # INDICATORS
            # ======================================

            ema20=snapshot.ema20,

            ema50=snapshot.ema50,

            ema200=snapshot.ema200,

            rsi=snapshot.rsi,

            macd=snapshot.macd,

            macd_signal=(
                snapshot.macd_signal
            ),

            atr=snapshot.atr,

            bb_upper=snapshot.bb_upper,

            bb_middle=snapshot.bb_middle,

            bb_lower=snapshot.bb_lower,

            # ======================================
            # PATTERN
            # ======================================

            pattern=snapshot.pattern,

            pattern_confidence=(
                snapshot.pattern_confidence
            ),

            # ======================================
            # SMART MONEY
            # ======================================

            bos=snapshot.bos,

            choch=snapshot.choch,

            liquidity_sweep=(
                snapshot.liquidity_sweep
            ),

            fair_value_gap=(
                snapshot.fair_value_gap
            ),

            order_block=(
                snapshot.order_block
            ),

            # ======================================
            # MARKET
            # ======================================

            market_trend=(
                snapshot.market_trend
            ),

            trading_session=(
                snapshot.trading_session
            ),

            volatility=(
                snapshot.volatility
            ),

            # ======================================
            # NEWS
            # ======================================

            news_impact=(
                snapshot.news_impact
            )

        )