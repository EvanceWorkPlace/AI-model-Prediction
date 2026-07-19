class MLDecisionService:

    MINIMUM_PROBABILITY = 0.60

    HIGH_CONFIDENCE = 0.75

    def evaluate(

        self,

        probability,

        rule_signal,

        rule_confidence

    ):

        # ==========================================
        # NO RULE SIGNAL
        # ==========================================

        if rule_signal == "WAIT":

            return {

                "decision":
                    "WAIT",

                "reason":
                    "No valid technical setup."

            }

        # ==========================================
        # LOW ML PROBABILITY
        # ==========================================

        if (

            probability
            <
            self.MINIMUM_PROBABILITY

        ):

            return {

                "decision":
                    "WAIT",

                "reason":
                    "ML probability too low."

            }

        # ==========================================
        # CONFIRMATION
        # ==========================================

        if rule_confidence < 60:

            return {

                "decision":
                    "WAIT",

                "reason":
                    "Rule confidence too low."

            }

        # ==========================================
        # TRADE
        # ==========================================

        if probability >= self.HIGH_CONFIDENCE:

            return {

                "decision":
                    rule_signal,

                "confidence":
                    probability,

                "strength":
                    "HIGH"

            }

        return {

            "decision":
                rule_signal,

            "confidence":
                probability,

            "strength":
                "MEDIUM"

        }