import json

from apps.ai_agent.schemas.llm_schema import (
    LLMAnalysis
)


class LLMResponseParser:

    def parse(

        self,

        response

    ):

        try:

            data = json.loads(

                response

            )

        except json.JSONDecodeError:

            return LLMAnalysis(

                summary=(
                    "LLM returned "
                    "an invalid response."
                ),

                risks=[

                    "LLM response "
                    "could not be parsed."

                ]

            )

        return LLMAnalysis(

            summary=data.get(

                "summary",

                ""

            ),

            candlestick_explanation=data.get(

                "candlestick_explanation",

                ""

            ),

            market_structure=data.get(

                "market_structure",

                ""

            ),

            confluence_analysis=data.get(

                "confluence_analysis",

                ""

            ),

            risks=data.get(

                "risks",

                []

            ),

            conflicts=data.get(

                "conflicts",

                []

            ),

            confirmation_needed=data.get(

                "confirmation_needed",

                []

            ),

            invalidation_conditions=data.get(

                "invalidation_conditions",

                []

            ),

            reasoning=data.get(

                "reasoning",

                ""

            )

        )