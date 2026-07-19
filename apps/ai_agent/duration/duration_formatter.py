class DurationFormatter:

    def format(

        self,

        minutes

    ):

        if minutes is None:

            return "Unknown"

        if minutes < 60:

            return (

                f"{minutes} minutes"

            )

        hours = minutes / 60

        if hours < 24:

            return (

                f"{hours:.1f} hours"

            )

        days = hours / 24

        if days < 7:

            return (

                f"{days:.1f} days"

            )

        weeks = days / 7

        return (

            f"{weeks:.1f} weeks"

        )