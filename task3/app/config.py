
import os
from dotenv import load_dotenv

load_dotenv()

# Google AI Studio API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

# Tool settings
MAX_TOOL_ROUNDS = 5

# Token budget settings
SYSTEM_TOKEN_BUDGET = 500
HISTORY_TOKEN_BUDGET = 3000
OUTPUT_TOKEN_BUDGET = 1000

# Conversation settings
HISTORY_WINDOW = 15

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

