from os import getenv

from dotenv import load_dotenv

load_dotenv()

DEFAULT_URL = "https://openrouter.ai/api/v1/chat/completions"

# Shared fallback API key; DRAW_API_KEY / GUESS_API_KEY override it per side.
OPENROUTER_API_KEY = getenv("OPENROUTER_API_KEY")

DRAW_API_KEY = getenv("DRAW_API_KEY") or OPENROUTER_API_KEY
GUESS_API_KEY = getenv("GUESS_API_KEY") or OPENROUTER_API_KEY

DRAW_URL = getenv("DRAW_URL", DEFAULT_URL)
GUESS_URL = getenv("GUESS_URL", DEFAULT_URL)

DRAW_HEADERS = {
    "Authorization": f"Bearer {DRAW_API_KEY}",
    "Content-Type": "application/json",
}
GUESS_HEADERS = {
    "Authorization": f"Bearer {GUESS_API_KEY}",
    "Content-Type": "application/json",
}

DRAW_MODEL = getenv("DRAW_MODEL", "openai/gpt-6-luna:floor")
GUESS_MODEL = getenv("GUESS_MODEL", "google/gemini-3.6-flash")
