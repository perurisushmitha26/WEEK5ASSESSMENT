import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
CLAUDE_MODEL = os.getenv(
    "CLAUDE_MODEL",
    "claude-3-5-haiku-20241022"
)

MAX_INPUT_TOKENS = int(
    os.getenv("MAX_INPUT_TOKENS", "2000")
)

OPENAI_INPUT_COST = float(
    os.getenv("OPENAI_INPUT_COST_PER_MILLION", "0.15")
)

OPENAI_OUTPUT_COST = float(
    os.getenv("OPENAI_OUTPUT_COST_PER_MILLION", "0.60")
)

CLAUDE_INPUT_COST = float(
    os.getenv("CLAUDE_INPUT_COST_PER_MILLION", "0.80")
)

CLAUDE_OUTPUT_COST = float(
    os.getenv("CLAUDE_OUTPUT_COST_PER_MILLION", "4.00")
)
