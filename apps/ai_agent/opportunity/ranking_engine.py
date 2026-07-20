class RankingEngine:

    def rank(

        self,

        opportunities

    ):

        ranked = sorted(

            opportunities,

            key=lambda opportunity:

                opportunity.get(

                    "score",

                    0

                ),

            reverse=True

        )

        for index, opportunity in enumerate(

            ranked,

            start=1

        ):

            opportunity[

                "rank"

            ] = index

        return ranked