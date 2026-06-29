"""
Application configuration using Pydantic Settings.

Centralizes all environment-driven settings so the rest of the app
remains decoupled from hard-coded values.
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or defaults."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Application
    app_name: str = "Smart Expense Tracker API"
    app_version: str = "1.0.0"
    debug: bool = False

    # Database — SQLite file lives alongside the backend package
    database_url: str = f"sqlite:///{Path(__file__).resolve().parent.parent / 'expense.db'}"

    # JWT
    secret_key: str = "CHANGE-ME-IN-PRODUCTION-use-a-long-random-secret"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24  # 24 hours

    # CORS
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    # Pagination defaults
    default_page_size: int = 10
    max_page_size: int = 100


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance (singleton per process)."""
    return Settings()
