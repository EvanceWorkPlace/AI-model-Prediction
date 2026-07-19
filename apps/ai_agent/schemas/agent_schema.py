from dataclasses import dataclass, field
from typing import Optional, Dict, Any


@dataclass
class AgentResult:

    agent_name: str

    signal: str = "WAIT"

    confidence: float = 0.0

    reasoning: str = ""

    data: Dict[str, Any] = field(
        default_factory=dict
    )

    errors: list = field(
        default_factory=list
    )


# AgentResult(

#     agent_name="TechnicalAgent",

#     signal="BUY",

#     confidence=0.82,

#     reasoning=(
#         "EMA20 is above EMA50 and "
#         "RSI confirms bullish momentum."
#     ),

#     data={

#         "rsi": 62,

#         "ema20": 18.42,

#         "ema50": 18.31

#     }

# )