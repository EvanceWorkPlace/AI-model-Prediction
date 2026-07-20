import json

from channels.generic.websocket import (

    AsyncWebsocketConsumer

)


class MarketDataConsumer(

    AsyncWebsocketConsumer

):

    async def connect(self):

        self.pair = (

            self.scope

            .get(

                "url_route",

                {}

            )

            .get(

                "kwargs",

                {}

            )

            .get(

                "pair",

                "USD-ZAR"

            )

        )

        self.timeframe = (

            self.scope

            .get(

                "url_route",

                {}

            )

            .get(

                "kwargs",

                {}

            )

            .get(

                "timeframe",

                "15m"

            )

        )

        self.group_name = (

            f"market_"

            f"{self.pair}_"

            f"{self.timeframe}"

        )

        await self.channel_layer.group_add(

            self.group_name,

            self.channel_name

        )

        await self.accept()

        await self.send(

            text_data=json.dumps(

                {

                    "type":
                        "connection",

                    "status":
                        "connected",

                    "pair":
                        self.pair,

                    "timeframe":
                        self.timeframe

                }

            )

        )

    async def disconnect(

        self,

        close_code

    ):

        await self.channel_layer.group_discard(

            self.group_name,

            self.channel_name

        )

    async def market_update(

        self,

        event

    ):

        await self.send(

            text_data=json.dumps(

                event[

                    "data"

                ]

            )

        )