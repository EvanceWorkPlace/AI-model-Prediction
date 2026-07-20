class OpportunityFilter:

    MINIMUM_SCORE = 60

    def filter(

        self,

        opportunities

    ):

        valid = []

        for opportunity in opportunities:

            score = opportunity.get(

                "score",

                0

            )

            if score >= self.MINIMUM_SCORE:

                valid.append(

                    opportunity

                )

        return valid