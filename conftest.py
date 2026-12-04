# Loaded automatically by pytest / `deepeval test run` for every test in this project.
# Loads the project-root .env so CONFIDENT_API_KEY is set and results upload to Confident AI.
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")
