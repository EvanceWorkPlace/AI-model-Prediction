import os


class ProviderConfig:

    PROVIDER = os.getenv(

        "FOREX_DATA_PROVIDER",

        "twelvedata"

    )

    TWELVE_DATA_API_KEY = os.getenv(

        "TWELVE_DATA_API_KEY"

    )

    TWELVE_DATA_BASE_URL = os.getenv(

        "TWELVE_DATA_BASE_URL",

        "https://api.twelvedata.com"

    )