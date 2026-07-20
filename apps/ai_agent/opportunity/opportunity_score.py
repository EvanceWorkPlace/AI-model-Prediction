class OpportunityScore:

    WEIGHTS = {

        "technical": 15,

        "multi_timeframe": 20,

        "smc": 15,

        "pattern": 10,

        "ml": 20,

        "session": 10,

        "volatility": 5,

        "risk_reward": 5

    }

    def calculate(

        self,

        technical=0,

        multi_timeframe=0,

        smc=0,

        pattern=0,

        ml=0,

        session=0,

        volatility=0,

        risk_reward=0

    ):

        scores = {

            "technical":
                technical,

            "multi_timeframe":
                multi_timeframe,

            "smc":
                smc,

            "pattern":
                pattern,

            "ml":
                ml,

            "session":
                session,

            "volatility":
                volatility,

            "risk_reward":
                risk_reward

        }

        total = 0

        for component, score in scores.items():

            weight = self.WEIGHTS.get(

                component,

                0

            )

            # Each component should be 0-100
            weighted_score = (

                score
                *
                weight
                /
                100

            )

            total += weighted_score

        return round(

            min(

                total,

                100

            ),

            2

        )