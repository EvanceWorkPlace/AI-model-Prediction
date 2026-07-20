async function loadPairs(){

    const response = await fetch(API+"pairs/");

    const data = await response.json();

    console.log(data);

}

loadPairs();

let marketSocket = null;

function connectMarketSocket(
    pair,
    timeframe
) {

    if (marketSocket) {

        marketSocket.close();

    }

    const wsProtocol =
        window.location.protocol === "https:"
            ? "wss:"
            : "ws:";

    const encodedPair =
        pair.replace(
            "/",
            "-"
        );

    const url =
        `${wsProtocol}//` +
        `${window.location.host}` +
        `/ws/market/` +
        `${encodedPair}/` +
        `${timeframe}/`;

    marketSocket =
        new WebSocket(url);

    marketSocket.onopen = () => {

        updateConnectionStatus(
            "CONNECTED"
        );

    };

    marketSocket.onmessage = (
        event
    ) => {

        const data =
            JSON.parse(
                event.data
            );

        handleMarketUpdate(
            data
        );

    };

    marketSocket.onclose = () => {

        updateConnectionStatus(
            "DISCONNECTED"
        );

    };

    marketSocket.onerror = () => {

        updateConnectionStatus(
            "ERROR"
        );

    };

}
function updateConnectionStatus(
    status
) {

    const element =
        document.getElementById(
            "market-connection-status"
        );

    if (!element) {

        return;

    }

    element.textContent =
        `Market Data: ${status}`;

}

function handleMarketUpdate(
    data
) {

    if (
        data.type ===
        "candle_update"
    ) {

        updateCandlestickChart(
            data.candle
        );

    }

    if (
        data.type ===
        "opportunity_update"
    ) {

        updateOpportunityDashboard(
            data.opportunities
        );

    }

}