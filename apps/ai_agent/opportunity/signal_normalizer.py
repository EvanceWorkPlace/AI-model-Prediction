class SignalNormalizer:

    def signal_to_score(

        self,

        signal,

        confidence

    ):

        if signal == "BUY":

            return {

                "direction":
                    "BUY",

                "score":
                    confidence * 100

            }

        if signal == "SELL":

            return {

                "direction":
                    "SELL",

                "score":
                    confidence * 100

            }

        return {

            "direction":
                "WAIT",

            "score":
                0

        }