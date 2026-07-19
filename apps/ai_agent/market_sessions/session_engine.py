from datetime import datetime, timezone


class SessionEngine:

    def get_active_sessions(

        self,

        current_time=None

    ):

        if current_time is None:

            current_time = datetime.now(
                timezone.utc
            )

        hour = current_time.hour

        active_sessions = []

        # ==========================================
        # SYDNEY
        # ==========================================

        if (

            hour >= 22

            or

            hour < 7

        ):

            active_sessions.append(

                "Sydney"

            )

        # ==========================================
        # TOKYO
        # ==========================================

        if 0 <= hour < 9:

            active_sessions.append(

                "Tokyo"

            )

        # ==========================================
        # LONDON
        # ==========================================

        if 8 <= hour < 17:

            active_sessions.append(

                "London"

            )

        # ==========================================
        # NEW YORK
        # ==========================================

        if 13 <= hour < 22:

            active_sessions.append(

                "New York"

            )

        return active_sessions