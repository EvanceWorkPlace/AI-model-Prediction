TIMEFRAME_CONFIG = {

    "1D": {

        "role":
            "macro_trend",

        "weight":
            0.30,

        "priority":
            1

    },

    "4H": {

        "role":
            "market_structure",

        "weight":
            0.25,

        "priority":
            2

    },

    "1H": {

        "role":
            "trade_setup",

        "weight":
            0.25,

        "priority":
            3

    },

    "15M": {

        "role":
            "entry_confirmation",

        "weight":
            0.15,

        "priority":
            4

    },

    "5M": {

        "role":
            "precision_entry",

        "weight":
            0.05,

        "priority":
            5

    }

}