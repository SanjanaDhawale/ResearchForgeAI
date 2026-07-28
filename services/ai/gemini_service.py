from google import genai
from google.genai import types

from utils.config.settings import settings


class GeminiService:
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate(self, prompt: str) -> str:
        try:
            response = self.client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.4,
                    max_output_tokens=8192,
                ),
            )

            if response.text:
                return response.text

            return "No response generated."

        except Exception as e:
            return f"Gemini Error:\n\n{str(e)}"


gemini_service = GeminiService()