class OpportunityLabel:

    def get_label(

        self,

        score

    ):

        if score >= 80:

            return "STRONG_OPPORTUNITY"

        if score >= 60:

            return "WATCHLIST"

        if score >= 40:

            return "WEAK"

        return "IGNORE"