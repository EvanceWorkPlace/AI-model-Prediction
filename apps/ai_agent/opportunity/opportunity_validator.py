class OpportunityValidator:

    def validate(

        self,

        opportunity

    ):

        score = opportunity.get(

            "score",

            0

        )

        direction = opportunity.get(

            "direction",

            "WAIT"

        )

        components = opportunity.get(

            "components",

            {}

        )

        mtf_score = components.get(

            "multi_timeframe",

            0

        )

        ml_score = components.get(

            "ml",

            0

        )

        # ==========================================
        # NO SIGNAL
        # ==========================================

        if direction == "WAIT":

            return {

                "valid":
                    False,

                "reason":
                    "No directional signal."

            }

        # ==========================================
        # MTF VALIDATION
        # ==========================================

        if mtf_score < 60:

            return {

                "valid":
                    False,

                "reason":
                    (
                        "Multi-timeframe "
                        "alignment is too weak."
                    )

            }

        # ==========================================
        # ML VALIDATION
        # ==========================================

        if ml_score < 55:

            return {

                "valid":
                    False,

                "reason":
                    (
                        "ML probability "
                        "is too low."
                    )

            }

        # ==========================================
        # SCORE
        # ==========================================

        if score < 60:

            return {

                "valid":
                    False,

                "reason":
                    (
                        "Opportunity score "
                        "is below threshold."
                    )

            }

        return {

            "valid":
                True,

            "reason":
                (
                    "Opportunity passed "
                    "validation."
                )

        }