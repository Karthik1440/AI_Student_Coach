import os
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

AVAILABLE_MODELS = ["llama-3.1-70b-versatile", "llama-2-70b-chat"]

GROQ_MODEL = "llama-3.1-70b-versatile"

if GROQ_MODEL not in AVAILABLE_MODELS:
    print(f"[WARNING] Model '{GROQ_MODEL}' unavailable. Switching to default.")
    GROQ_MODEL = AVAILABLE_MODELS[0]


EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

RESPONSE_MODES = ["Concise", "Detailed"]
DEFAULT_MODE = "Concise"

# ------------------------------
DOCUMENTS_FOLDER = "data/interview_docs"
GROQ_RATE_LIMIT = 30  
GROQ_RPM_DELAY = 2   

GROQ_TIMEOUT = 30       
GROQ_MAX_TOKENS = 1024
GROQ_TEMPERATURE = 0.7

GROQ_INFO = {
    "free_tier": True,
    "daily_limit": "Unlimited",
    "monthly_tokens": "Unlimited",
    "rate_limit": f"{GROQ_RATE_LIMIT} req/min",
    "response_time": "~1-2 seconds",
    "models": {
        "llama-3.1-70b-versatile": "Fast, powerful (Recommended)",
        "llama-2-70b-chat": "Accurate, detailed"
    }
}
