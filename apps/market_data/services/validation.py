from decimal import Decimal


class CandleValidationService:

    def validate(

        self,

        candle

    ):

        errors = []

        open_price = Decimal(

            str(

                candle["open"]

            )

        )

        high_price = Decimal(

            str(

                candle["high"]

            )

        )

        low_price = Decimal(

            str(

                candle["low"]

            )

        )

        close_price = Decimal(

            str(

                candle["close"]

            )

        )

        # ==========================================
        # OHLC VALIDATION
        # ==========================================

        if high_price < low_price:

            errors.append(

                "High price is below low price."

            )

        if high_price < open_price:

            errors.append(

                "High price is below open price."

            )

        if high_price < close_price:

            errors.append(

                "High price is below close price."

            )

        if low_price > open_price:

            errors.append(

                "Low price is above open price."

            )

        if low_price > close_price:

            errors.append(

                "Low price is above close price."

            )

        # ==========================================
        # NEGATIVE PRICE
        # ==========================================

        if (

            open_price <= 0

            or high_price <= 0

            or low_price <= 0

            or close_price <= 0

        ):

            errors.append(

                "Price must be greater than zero."

            )

        return {

            "valid":
                len(errors) == 0,

            "errors":
                errors

        }