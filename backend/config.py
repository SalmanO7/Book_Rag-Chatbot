from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # Qdrant settings
    qdrant_url: str = os.getenv("QDRANT_URL", "")
    qdrant_api_key: str = os.getenv("QDRANT_API_KEY", "")

    # Database settings
    database_url: str = os.getenv("DATABASE_URL", "")

    # OpenAI settings
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")

    # Hugging Face settings
    hf_token: Optional[str] = os.getenv("HF_TOKEN")

    # Application settings
    app_name: str = "Chatbot RAG API"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"

    class Config:
        env_file = ".env"

settings = Settings()