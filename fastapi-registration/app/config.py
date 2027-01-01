"""Settings: configuration comes from environment variables (or a .env file), never hard-coded in the code."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Each field is read from an environment variable with the same name (case-insensitive),
    # e.g. SECRET_KEY=... in the shell or in .env. The values here are only development defaults.
    app_name: str = "Registration API"
    database_url: str = "sqlite:///./app.db"
    # Signs the JWTs. Generate a real one with:  python -c "import secrets; print(secrets.token_hex(32))"
    secret_key: str = "dev-only-secret-change-me-in-production-0123456789"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(env_file=".env")


@lru_cache  # read the environment once, then reuse the same Settings object everywhere
def get_settings() -> Settings:
    return Settings()
