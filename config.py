import os
from dotenv import load_dotenv

load_dotenv()  # 👈 THIS LINE IS CRITICAL

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
