from apps.ai_agent.llm.client import (
    LLMClient
)

from apps.ai_agent.llm.prompts import (
    SYSTEM_PROMPT,
    build_market_prompt
)

from apps.ai_agent.llm.response_parser import (
    LLMResponseParser
)


class LLMAgent:

    def __init__(self):

        self.client = (

            LLMClient()

        )

        self.parser = (

            LLMResponseParser()

        )

    def analyze(

        self,

        market_data

    ):

        prompt = (

            build_market_prompt(

                market_data

            )

        )

        response = (

            self.client

            .analyze(

                SYSTEM_PROMPT,

                prompt

            )

        )

        return (

            self.parser

            .parse(

                response

            )

        )