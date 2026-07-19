class ModelQualityService:

    MIN_ROC_AUC = 0.55

    MIN_PROFIT_FACTOR = 1.10

    MAX_DRAWDOWN = 30

    MIN_TRADES = 100

    def evaluate(

        self,

        report

    ):

        classification = (

            report[
                "classification"
            ]

        )

        trading = (

            report[
                "trading"
            ]

        )

        reasons = []

        approved = True

        # ==========================================
        # ROC AUC
        # ==========================================

        if (

            classification[
                "roc_auc"
            ]

            <

            self.MIN_ROC_AUC

        ):

            approved = False

            reasons.append(

                "ROC-AUC below minimum."

            )

        # ==========================================
        # PROFIT FACTOR
        # ==========================================

        if (

            trading[
                "profit_factor"
            ]

            <

            self.MIN_PROFIT_FACTOR

        ):

            approved = False

            reasons.append(

                "Profit factor too low."

            )

        # ==========================================
        # DRAWDOWN
        # ==========================================

        if (

            trading[
                "max_drawdown"
            ]

            >

            self.MAX_DRAWDOWN

        ):

            approved = False

            reasons.append(

                "Maximum drawdown too high."

            )

        # ==========================================
        # TRADE COUNT
        # ==========================================

        if (

            trading[
                "total_trades"
            ]

            <

            self.MIN_TRADES

        ):

            approved = False

            reasons.append(

                "Not enough trades."

            )

        return {

            "approved":
                approved,

            "reasons":
                reasons

        }