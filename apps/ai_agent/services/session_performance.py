from django.db.models import (

    Count,

    Avg,

    Q

)

from apps.ai_agent.models import (

    PairSessionPerformance

)


class SessionPerformanceService:

    def get_performance(

        self,

        pair,

        timeframe,

        session

    ):

        performance = (

            PairSessionPerformance

            .objects

            .filter(

                pair=pair,

                timeframe=timeframe,

                session=session

            )

            .first()

        )

        if not performance:

            return None

        return {

            "total_trades":
                performance.total_trades,

            "win_rate":
                performance.win_rate,

            "profit_factor":
                performance.profit_factor,

            "average_duration_minutes":
                performance.average_duration_minutes,

            "median_duration_minutes":
                performance.median_duration_minutes

        }