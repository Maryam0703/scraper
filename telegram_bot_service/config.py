import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
