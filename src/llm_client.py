
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class GroqClient:

    def __init__(self, model="openai/gpt-oss-20b"):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing from .env"
            )

        self.client = Groq(api_key=api_key)
        self.model = model

    def extract(self, prompt: str, schema):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": ("You are a precise document information "
            "extraction system. "
            "Extract only information present in the "
            "document. "
            "Return the extracted information as valid "
            "JSON. Do not include Markdown or any text "
            "outside the JSON object."
        )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={
                "type": "json_object"
            },
            temperature=0
        )

        result = response.choices[0].message.content

        if not result:
            raise ValueError(
                "Groq returned an empty response"
            )

        return schema.model_validate_json(result)
