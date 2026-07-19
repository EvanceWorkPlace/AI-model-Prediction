from apps.ai_agent.schemas.agent_schema import (
    AgentResult
)


class RiskAgent:

    def analyze(

        self,

        market_data,

        signal

    ):

        atr = (

            market_data.get(

                "atr",

                0

            )

        )

        entry = (

            market_data.get(

                "entry_price"

            )

        )

        if not entry or not atr:

            return AgentResult(

                agent_name="RiskAgent",

                signal="WAIT",

                confidence=0,

                reasoning=(

                    "Insufficient data "
                    "for risk calculation."

                )

            )

        risk_distance = (

            atr * 1.5

        )

        reward_distance = (

            atr * 3

        )

        if signal == "BUY":

            stop_loss = (

                entry
                -
                risk_distance

            )

            take_profit = (

                entry
                +
                reward_distance

            )

        elif signal == "SELL":

            stop_loss = (

                entry
                +
                risk_distance

            )

            take_profit = (

                entry
                -
                reward_distance

            )

        else:

            stop_loss = None

            take_profit = None

        return AgentResult(

            agent_name="RiskAgent",

            signal=signal,

            confidence=0.8,

            reasoning=(

                "Risk reward ratio "
                "configured at approximately 1:2."

            ),

            data={

                "entry":
                    entry,

                "stop_loss":
                    stop_loss,

                "take_profit":
                    take_profit,

                "risk_reward":
                    2.0

            }

        )