let currentPair = "USD/ZAR";

let currentTimeframe = "15m";

let socket;


function connectMarket() {

    if (socket) {

        socket.disconnect();

    }


    socket = new MarketWebSocket(

        currentPair,

        currentTimeframe,

        handleMarketUpdate

    );


    socket.connect();

}


function handleMarketUpdate(

    data

) {

    if (

        data.event ===

        "connection"

    ) {

        document

            .getElementById(

                "dataStatus"

            )

            .textContent =

                "Connected";

        return;

    }


    if (

        !data.candle

    ) {

        return;

    }


    const candle =

        data.candle;


    document

        .getElementById(

            "currentPair"

        )

        .textContent =

            data.pair;


    document

        .getElementById(

            "currentPrice"

        )

        .textContent =

            candle.close;


    document

        .getElementById(

            "dataStatus"

        )

        .textContent =

            candle.is_closed

                ? "Candle Closed"

                : "Live";


    updateChart(

        candle

    );

}


document

    .getElementById(

        "pairSelect"

    )

    .addEventListener(

        "change",

        function() {

            currentPair =

                this.value;

            connectMarket();

        }

    );


document

    .getElementById(

        "timeframeSelect"

    )

    .addEventListener(

        "change",

        function() {

            currentTimeframe =

                this.value;

            connectMarket();

        }

    );


connectMarket();