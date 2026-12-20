
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load API key
env_file = Path(__file__).parent / ".env"
load_dotenv(env_file, override=True)

api_key = os.getenv("GEMINI_API_KEY")

print("Environment file:", env_file)
print("API key loaded:", bool(api_key))

if api_key:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents="Say hello and confirm Gemini is working."
        )

        print("\nSUCCESS! Gemini AI is connected.")
        print(response.text)

    except Exception as error:
        print("\nGEMINI ERROR:")
        print(type(error).__name__, error)

else:
    print("API KEY NOT FOUND")

