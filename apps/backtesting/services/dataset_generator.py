import pandas as pd

class DatasetGenerator:

    def build(self, trades):

        rows = []

        for trade in trades:

            rows.append({

                "ema20": trade.ema20,

                "ema50": trade.ema50,

                "ema200": trade.ema200,

                "rsi": trade.rsi,

                "macd": trade.macd,

                "atr": trade.atr,

                "bos": trade.bos,

                "fvg": trade.fvg,

                "pattern": trade.pattern,

                "session": trade.session,

                "news": trade.news,

                "label": 1 if trade.result == "TP" else 0

            })

        return pd.DataFrame(rows)

class ReportGenerator:

    def generate(self, trades):

        total = len(trades)

        wins = sum(
            t.result == "TP"
            for t in trades
        )

        losses = sum(
            t.result == "SL"
            for t in trades
        )

        return {

            "total_trades": total,

            "wins": wins,

            "losses": losses,

            "win_rate": round(
                wins / total * 100,
                2
            ) if total else 0
        }