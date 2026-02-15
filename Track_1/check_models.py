import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
else:
    genai.configure(api_key=api_key)
    with open("models.txt", "w") as f:
        try:
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    f.write(f"Model: {m.name}\n")
                    print(f"Model: {m.name}")
        except Exception as e:
            f.write(f"Error listing models: {e}\n")
            print(f"Error listing models: {e}")
