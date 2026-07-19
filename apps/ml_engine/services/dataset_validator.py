class DatasetValidator:

    REQUIRED_COLUMNS = [

        "timestamp",

        "close",

        "ema20",

        "ema50",

        "ema200",

        "rsi",

        "macd",

        "macd_signal",

        "atr",

        "bb_upper",

        "bb_middle",

        "bb_lower",

        "label",

    ]

    def validate(self, dataframe):

        errors = []

        # Check columns

        for column in self.REQUIRED_COLUMNS:

            if column not in dataframe.columns:

                errors.append(
                    f"Missing column: {column}"
                )

        if errors:

            return False, errors

        # Check dataset size

        if len(dataframe) < 500:

            errors.append(
                "Dataset contains fewer "
                "than 500 samples."
            )

        # Check labels

        labels = set(
            dataframe["label"]
            .dropna()
            .unique()
        )

        if not labels.issubset({0, 1}):

            errors.append(
                "Labels must contain only "
                "0 or 1."
            )

        # Check class balance

        if len(labels) < 2:

            errors.append(
                "Dataset contains only "
                "one target class."
            )

        return (
            len(errors) == 0,
            errors
        )