from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

MODEL_NAME = "gemini-2.5-flash"

client = genai.Client(api_key=os.getenv("GOOGLE_GEMINI_API_KEY")) 