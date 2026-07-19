from openai import OpenAI

from django.conf import settings


class LLMClient:

    def __init__(self):

        self.client = OpenAI(

            api_key=settings.OPENAI_API_KEY

        )

    def analyze(

        self,

        system_prompt,

        user_prompt

    ):

        response = (

            self.client.responses.create(

                model="gpt-4.1-mini",

                instructions=system_prompt,

                input=user_prompt,

            )

        )

        return response.output_text



# class LLMClient:

#     def __init__(self):

#         self.client = OpenAI(

#             api_key=settings.OPENAI_API_KEY

#         )

#     def analyze(

#         self,

#         system_prompt,

#         user_prompt

#     ):

#         response = (

#             self.client.responses.create(

#                 model=settings.OPENAI_MODEL,

#                 instructions=system_prompt,

#                 input=user_prompt,

#             )

#         )

#         return response.output_text