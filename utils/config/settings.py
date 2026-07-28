from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    def __init__(self):
        self.GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


settings = Settings()