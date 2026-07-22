const chartContainer =

    document.getElementById(

        "tradingChart"

    );


const chart =

    LightweightCharts

        .createChart(

            chartContainer,

            {

                width:

                    chartContainer

                        .clientWidth,

                height:

                    500,

                layout: {

                    textColor:

                        "#333"

                }

            }

        );


const candleSeries =

    chart.addCandlestickSeries();


function updateChart(

    candle

) {

    const timestamp =

        Math.floor(

            new Date(

                candle.timestamp

            ).getTime()

            /

            1000

        );


    candleSeries.update({

        time:

            timestamp,

        open:

            Number(

                candle.open

            ),

        high:

            Number(

                candle.high

            ),

        low:

            Number(

                candle.low

            ),

        close:

            Number(

                candle.close

            )

    });

}