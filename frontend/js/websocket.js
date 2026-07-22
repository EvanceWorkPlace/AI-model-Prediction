class MarketWebSocket {

    constructor(

        pair,

        timeframe,

        onMessage

    ) {

        this.pair = pair;

        this.timeframe = timeframe;

        this.onMessage = onMessage;

        this.socket = null;

    }


    connect() {

        const protocol =

            window.location.protocol === "https:"

                ? "wss"

                : "ws";


        const host =

            window.location.host;


        const url =

            `${protocol}://${host}` +

            `/ws/market/` +

            `${this.pair}/` +

            `${this.timeframe}/`;


        this.socket =

            new WebSocket(

                url

            );


        this.socket.onopen = () => {

            console.log(

                "Market WebSocket connected"

            );

        };


        this.socket.onmessage = (

            event

        ) => {

            const data =

                JSON.parse(

                    event.data

                );


            this.onMessage(

                data

            );

        };


        this.socket.onclose = () => {

            console.log(

                "WebSocket disconnected"

            );

            setTimeout(

                () => this.connect(),

                5000

            );

        };

    }


    disconnect() {

        if (

            this.socket

        ) {

            this.socket.close();

        }

    }

}