from .config import (

    ProviderConfig

)

from .provider import (

    TwelveDataProvider

)


def get_market_data_provider():

    provider = (

        ProviderConfig

        .PROVIDER

        .lower()

    )

    if provider == "twelvedata":

        return (

            TwelveDataProvider()

        )

    raise ValueError(

        f"Unsupported provider: "
        f"{provider}"

    )