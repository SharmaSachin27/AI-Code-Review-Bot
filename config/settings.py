from dotenv import load_dotenv
from pathlib import Path
import os

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Full path to .env file
env_path = BASE_DIR / ".env"

# Load .env
load_dotenv(env_path)

# Read variables
GITLAB_TOKEN = os.getenv("GITLAB_TOKEN")
GITLAB_PROJECT_ID = os.getenv("GITLAB_PROJECT_ID")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")