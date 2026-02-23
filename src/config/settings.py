import os

from dotenv import load_dotenv

load_dotenv()

url = "https://loteriascaixa-api.herokuapp.com/api/megasena"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")