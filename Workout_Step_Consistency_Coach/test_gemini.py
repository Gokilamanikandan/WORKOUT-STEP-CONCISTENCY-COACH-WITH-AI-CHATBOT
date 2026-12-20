import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = "AQ.Ab8RN6KuHiCG74AbVACAw_ERRDZAiId_fRxSrBAcGucorlUHLw"

if not api_key:
    print("API KEY NOT FOUND - Check your .env file")
else:
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents="Say: Gemini AI connection successful!"
        )
        print("Gemini connection successful!")
        print(response.text)

    except Exception as e:
        print("Connection failed:")
        print(type(e).__name__, e)
