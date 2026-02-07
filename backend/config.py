from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Using SQLite for local development/testing
    DATABASE_URL: Optional[str] = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-super-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()