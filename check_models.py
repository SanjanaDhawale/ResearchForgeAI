from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("=" * 100)
print("MODELS THAT SUPPORT generateContent")
print("=" * 100)

for model in client.models.list():
    try:
        methods = getattr(model, "supported_actions", None)

        if methods is None:
            methods = getattr(model, "supported_generation_methods", [])

        if methods:
            print(f"\n{model.name}")
            print(methods)

    except Exception:
        pass