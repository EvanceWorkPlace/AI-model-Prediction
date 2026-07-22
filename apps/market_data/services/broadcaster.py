from asgiref.sync import async_to_sync

from channels.layers import get_channel_layer


class MarketDataBroadcaster:

    def broadcast(

        self,

        pair,

        timeframe,

        candle,

        event_type

    ):

        channel_layer = (

            get_channel_layer()

        )

        group_name = (

            f"market_"

            f"{pair.replace('/', '-')}"

            f"_"

            f"{timeframe}"

        )

        data = {

            "event":
                event_type,

            "pair":
                pair,

            "timeframe":
                timeframe,

            "candle": {

                "timestamp":
                    candle.timestamp.isoformat(),

                "open":
                    str(

                        candle.open

                    ),

                "high":
                    str(

                        candle.high

                    ),

                "low":
                    str(

                        candle.low

                    ),

                "close":
                    str(

                        candle.close

                    ),

                "is_closed":
                    candle.is_closed,

            }

        }

        async_to_sync(

            channel_layer.group_send

        )(

            group_name,

            {

                "type":
                    "market_update",

                "data":
                    data

            }

        )