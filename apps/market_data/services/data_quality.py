class DataQualityScorer:

    def calculate(

        self,

        total,

        invalid,

        missing,

        duplicates

    ):

        if total <= 0:

            return 0

        invalid_penalty = (

            invalid / total

        ) * 100

        missing_penalty = (

            missing / total

        ) * 100

        duplicate_penalty = (

            duplicates / total

        ) * 100

        score = (

            100

            - invalid_penalty

            - missing_penalty

            - duplicate_penalty

        )

        return max(

            round(

                score,

                2

            ),

            0

        )

    def status(

        self,

        score

    ):

        if score >= 98:

            return "EXCELLENT"

        if score >= 95:

            return "GOOD"

        if score >= 90:

            return "WARNING"

        return "BAD"