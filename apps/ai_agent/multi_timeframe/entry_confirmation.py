class EntryConfirmation:

    def evaluate(

        self,

        timeframe_results,

        alignment

    ):

        daily = (

            timeframe_results[
                "1D"
            ].signal

        )

        four_hour = (

            timeframe_results[
                "4H"
            ].signal

        )

        one_hour = (

            timeframe_results[
                "1H"
            ].signal

        )

        fifteen = (

            timeframe_results[
                "15M"
            ].signal

        )

        five = (

            timeframe_results[
                "5M"
            ].signal

        )

        direction = (

            alignment[
                "direction"
            ]

        )

        # ==========================================
        # BULLISH SETUP
        # ==========================================

        if direction == "BUY":

            if (

                daily == "BUY"

                and

                four_hour == "BUY"

                and

                one_hour == "BUY"

            ):

                if (

                    fifteen == "BUY"

                    and

                    five == "BUY"

                ):

                    return {

                        "status":
                            "CONFIRMED",

                        "signal":
                            "BUY",

                        "reason":
                            (
                                "Higher timeframes "
                                "and entry timeframes "
                                "are aligned."
                            )

                    }

                return {

                    "status":
                        "WAIT",

                    "signal":
                        "BUY",

                    "reason":
                        (
                            "Higher timeframe "
                            "trend is bullish, "
                            "but entry confirmation "
                            "is incomplete."
                        )

                }

        # ==========================================
        # BEARISH SETUP
        # ==========================================

        if direction == "SELL":

            if (

                daily == "SELL"

                and

                four_hour == "SELL"

                and

                one_hour == "SELL"

            ):

                if (

                    fifteen == "SELL"

                    and

                    five == "SELL"

                ):

                    return {

                        "status":
                            "CONFIRMED",

                        "signal":
                            "SELL",

                        "reason":
                            (
                                "Higher timeframes "
                                "and entry timeframes "
                                "are aligned."
                            )

                    }

                return {

                    "status":
                        "WAIT",

                    "signal":
                        "SELL",

                    "reason":
                        (
                            "Higher timeframe "
                            "trend is bearish, "
                            "but entry confirmation "
                            "is incomplete."
                        )

                }

        return {

            "status":
                "WAIT",

            "signal":
                "WAIT",

            "reason":
                (
                    "Timeframe structure "
                    "does not support "
                    "a confirmed setup."
                )

        }