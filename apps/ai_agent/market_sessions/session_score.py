class SessionScore:

    DEFAULT_SCORES = {

        "Sydney": 0.50,

        "Tokyo": 0.60,

        "London": 0.85,

        "New York": 0.85,

        "London-New York": 0.95

    }

    def calculate(

        self,

        pair,

        session,

        historical_score=None

    ):

        if historical_score is not None:

            return historical_score

        return self.DEFAULT_SCORES.get(

            session,

            0.50

        )