class ConfidenceService:

    WEIGHTS = {

        "TechnicalAgent":
            0.25,

        "SMCAgent":
            0.25,

        "PatternAgent":
            0.10,

        "MLAgent":
            0.30,

        "RiskAgent":
            0.10

    }

    def calculate(

        self,

        results

    ):

        buy_score = 0

        sell_score = 0

        total_weight = 0

        for result in results:

            weight = (

                self.WEIGHTS.get(

                    result.agent_name,

                    0

                )

            )

            if result.signal == "BUY":

                buy_score += (

                    result.confidence
                    *
                    weight

                )

            elif result.signal == "SELL":

                sell_score += (

                    result.confidence
                    *
                    weight

                )

            total_weight += weight

        if total_weight == 0:

            return {

                "signal":
                    "WAIT",

                "confidence":
                    0

            }

        if buy_score > sell_score:

            signal = "BUY"

            confidence = buy_score

        elif sell_score > buy_score:

            signal = "SELL"

            confidence = sell_score

        else:

            signal = "WAIT"

            confidence = 0

        return {

            "signal":
                signal,

            "confidence":
                round(

                    confidence,

                    4

                )

        }