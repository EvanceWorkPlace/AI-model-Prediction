self.trading_window = (

    TradingWindowEngine()

)

self.duration_engine = (

    DurationEngine()

)

trading_window = (

    self.trading_window

    .analyze(

        pair=market_data.get(

            "pair"

        ),

        current_time=market_data.get(

            "current_time"

        )

    )

)
historical_performance = (

    self.session_performance

    .get_performance(

        pair=market_data.get(

            "pair"

        ),

        timeframe=market_data.get(

            "timeframe"

        ),

        session=trading_window.get(

            "session"

        )

    )

)
duration = (

    self.duration_engine

    .calculate(

        historical_performance

    )

)