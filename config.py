import os
from dotenv import load_dotenv

load_dotenv()

SEARCH_KEYWORDS = [
    "android developer",
    "kotlin developer",
    "mobile app developer",
    "backend developer",
    "web developer",
    "android mentor"
]

MIN_SCORE_TO_NOTIFY = 5

WHATSAPP_TO = os.getenv("WHATSAPP_TO")