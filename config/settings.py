import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ---------------------------------------------------
# GitHub Configuration
# ---------------------------------------------------

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")


# ---------------------------------------------------
# AI Model Configuration
# ---------------------------------------------------

AI_API_KEY = os.getenv("AI_API_KEY")

# OpenAI-compatible endpoint
AI_API_URL = os.getenv(
    "AI_API_URL",
    "https://api.openai.com/v1/chat/completions"
)

# Default model
AI_MODEL = os.getenv(
    "AI_MODEL",
    "gpt-4.1-mini"
)


# ---------------------------------------------------
# Server Configuration
# ---------------------------------------------------

SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", 8000))


# ---------------------------------------------------
# Optional Database Config
# ---------------------------------------------------

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///analysis.db"
)