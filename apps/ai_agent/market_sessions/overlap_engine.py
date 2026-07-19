class OverlapEngine:

    OVERLAPS = {

        "Sydney-Tokyo": {

            "sessions": [

                "Sydney",

                "Tokyo"

            ],

            "quality": 0.50

        },

        "Tokyo-London": {

            "sessions": [

                "Tokyo",

                "London"

            ],

            "quality": 0.60

        },

        "London-New York": {

            "sessions": [

                "London",

                "New York"

            ],

            "quality": 0.95

        }

    }

    def detect(

        self,

        active_sessions

    ):

        if len(

            active_sessions

        ) < 2:

            return {

                "is_overlap":
                    False,

                "name":
                    None,

                "quality":
                    0

            }

        for name, data in (

            self.OVERLAPS.items()

        ):

            if all(

                session

                in active_sessions

                for session

                in data["sessions"]

            ):

                return {

                    "is_overlap":
                        True,

                    "name":
                        name,

                    "quality":
                        data["quality"]

                }

        return {

            "is_overlap":
                True,

            "name":
                "Multiple Sessions",

            "quality":
                0.60

        }