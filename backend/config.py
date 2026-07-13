import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# Dynamically calculate the absolute path to your project root folder
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE_PATH = BASE_DIR / ".env"

print(ENV_FILE_PATH)

class Settings(BaseSettings):
    docs_path: str
    chroma_path: str
    api_key: str

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE_PATH), # Explicitly absolute path string
        env_file_encoding="utf-8",
    )

# Double-check for local troubleshooting logging
if not ENV_FILE_PATH.exists():
    print(f"⚠️ Troubleshooting warning: Pydantic configuration source file missing at {ENV_FILE_PATH}")

settings = Settings()