class DecisionEngine:

    MIN_CONFIDENCE = 0.65

    MIN_SESSION_SCORE = 0.60

    def decide(

        self,

        aggregated,

        risk_result,

        trading_window=None,

        mtf_confirmation=None

    ):

        signal = (

            aggregated.get(

                "signal",

                "WAIT"

            )

        )

        confidence = (

            aggregated.get(

                "confidence",

                0

            )

        )

        # ==========================================
        # NO SIGNAL
        # ==========================================

        if signal == "WAIT":

            return {

                "decision":
                    "WAIT",

                "confidence":
                    confidence,

                "reason":
                    "Agents do not agree."

            }

        # ==========================================
        # CONFIDENCE
        # ==========================================

        if confidence < (

            self.MIN_CONFIDENCE

        ):

            return {

                "decision":
                    "WAIT",

                "confidence":
                    confidence,

                "reason":
                    (
                        "Confidence is below "
                        "the required threshold."
                    )

            }

        # ==========================================
        # MULTI-TIMEFRAME
        # ==========================================

        if mtf_confirmation:

            if (

                mtf_confirmation.get(

                    "status"

                )

                !=

                "CONFIRMED"

            ):

                return {

                    "decision":
                        "WAIT",

                    "confidence":
                        confidence,

                    "reason":
                        (
                            "Multi-timeframe "
                            "entry confirmation "
                            "is incomplete."
                        )

                }

        # ==========================================
        # SESSION
        # ==========================================

        if trading_window:

            if not trading_window.get(

                "tradeable",

                False

            ):

                return {

                    "decision":
                        "WAIT",

                    "confidence":
                        confidence,

                    "reason":
                        (
                            "Current trading "
                            "session is not "
                            "historically favorable."
                        )

                }

        # ==========================================
        # RISK
        # ==========================================

        if (

            risk_result.signal

            !=

            signal

        ):

            return {

                "decision":
                    "WAIT",

                "confidence":
                    confidence,

                "reason":
                    (
                        "Risk engine rejected "
                        "the proposed signal."
                    )

            }

        # ==========================================
        # FINAL
        # ==========================================

        return {

            "decision":
                signal,

            "confidence":
                confidence,

            "reason":
                (
                    "Multi-agent, multi-timeframe, "
                    "session and risk confirmation "
                    "passed."
                )

        }