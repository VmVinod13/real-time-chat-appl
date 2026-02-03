import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # if you ever use OpenAI
GROQ_API_KEY = ""

if not GROQ_API_KEY and not OPENAI_API_KEY:
    raise ValueError("Set GROQ_API_KEY (or OPENAI_API_KEY).")