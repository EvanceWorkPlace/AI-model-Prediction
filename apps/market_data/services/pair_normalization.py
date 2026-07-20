class PairNormalizer:

    @staticmethod
    def internal_to_provider(

        pair

    ):

        return pair.replace(

            "/",

            ""

        ).upper()

    @staticmethod
    def provider_to_internal(

        pair

    ):

        pair = pair.replace(

            "_",

            ""

        ).replace(

            "-",

            ""

        ).upper()

        if len(pair) != 6:

            return pair

        return (

            pair[:3]

            +

            "/"

            +

            pair[3:]

        )