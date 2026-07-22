function calculateEMA(

    prices,

    period

) {

    if (

        prices.length < period

    ) {

        return null;

    }


    const multiplier =

        2 /

        (

            period + 1

        );


    let ema =

        prices

            .slice(

                0,

                period

            )

            .reduce(

                (

                    sum,

                    price

                ) =>

                    sum + price,

                0

            )

            /

            period;


    for (

        let i = period;

        i < prices.length;

        i++

    ) {

        ema =

            (

                prices[i]

                -

                ema

            )

            *

            multiplier

            +

            ema;

    }


    return ema;

}
function calculateRSI(

    prices,

    period = 14

) {

    if (

        prices.length <= period

    ) {

        return null;

    }


    let gains = 0;

    let losses = 0;


    for (

        let i = 1;

        i <= period;

        i++

    ) {

        const change =

            prices[i]

            -

            prices[i - 1];


        if (

            change >= 0

        ) {

            gains += change;

        } else {

            losses -= change;

        }

    }


    const averageGain =

        gains / period;


    const averageLoss =

        losses / period;


    if (

        averageLoss === 0

    ) {

        return 100;

    }


    const rs =

        averageGain

        /

        averageLoss;


    return (

        100

        -

        (

            100

            /

            (

                1 + rs

            )

        )

    );

}