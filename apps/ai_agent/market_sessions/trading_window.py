from datetime import datetime, timezone

from apps.ai_agent.market_sessions.session_engine import (
    SessionEngine
)

from apps.ai_agent.market_sessions.overlap_engine import (
    OverlapEngine
)

from apps.ai_agent.market_sessions.session_score import (
    SessionScore
)


class TradingWindowEngine:

    def __init__(self):

        self.session_engine = (

            SessionEngine()

        )

        self.overlap_engine = (

            OverlapEngine()

        )

        self.session_score = (

            SessionScore()

        )

    def analyze(

        self,

        pair,

        current_time=None,

        historical_score=None

    ):

        if current_time is None:

            current_time = datetime.now(

                timezone.utc

            )

        active_sessions = (

            self.session_engine

            .get_active_sessions(

                current_time

            )

        )

        overlap = (

            self.overlap_engine

            .detect(

                active_sessions

            )

        )

        if overlap["is_overlap"]:

            session_name = (

                overlap["name"]

            )

        elif active_sessions:

            session_name = (

                active_sessions[0]

            )

        else:

            session_name = "Market Closed"

        score = (

            self.session_score

            .calculate(

                pair,

                session_name,

                historical_score

            )

        )

        return {

            "pair":
                pair,

            "active_sessions":
                active_sessions,

            "session":
                session_name,

            "is_overlap":
                overlap[
                    "is_overlap"
                ],

            "overlap":
                overlap,

            "session_score":
                score,

            "tradeable":
                score >= 0.60

        }