from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    docs_path: str
    chroma_path: str
    api_key: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()