from market_data.services.candle_engine import (

    CandleEngine

)

from market_data.services.broadcaster import (

    MarketDataBroadcaster

)

from market_data.services.events import (

    CandleEvent

)


class RealtimeCandlePipeline:

    def __init__(self):

        self.engine = (

            CandleEngine()

        )

        self.broadcaster = (

            MarketDataBroadcaster()

        )

    def process_price(

        self,

        pair,

        timeframe,

        price,

        timestamp

    ):

        candle = (

            self.engine

            .update_candle(

                pair,

                timeframe,

                price,

                timestamp

            )

        )

        event = (

            CandleEvent

            .CANDLE_CLOSED

            if candle.is_closed

            else

            CandleEvent

            .CANDLE_UPDATE

        )

        self.broadcaster.broadcast(

            pair,

            timeframe,

            candle,

            event

        )

        return candle