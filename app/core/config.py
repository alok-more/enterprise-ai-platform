"""
Centralized application configuration.

RULE: no other file in this project should ever call os.getenv() or
os.environ directly. Every setting the app needs is declared here as a
typed field, and every other file imports the single `settings` instance
below.

Why this matters: if a required env var is missing or has the wrong type
(e.g. PORT="abc" instead of an int), the app fails LOUDLY at startup with
a clear Pydantic validation error — instead of failing silently or
crashing deep inside some unrelated request handler three hours later.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Each field below maps to an environment variable of the same name
    (case-insensitive). Values are loaded, in order of priority:
      1. Actual environment variables (highest priority — e.g. set in Docker/CI)
      2. Values in the .env file pointed to by model_config below
      3. The default= value given here (lowest priority)
    """

    # --- App metadata ---
    APP_NAME: str = "Enterprise AI Knowledge Platform"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"  # development | staging | production
    DEBUG: bool = True

    # --- Server ---
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # model_config tells Pydantic Settings WHERE to look for a .env file
    # and how to behave. This is Pydantic v2 syntax (SettingsConfigDict),
    # replacing the old `class Config:` inner-class style from Pydantic v1.
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",  # ignore unrelated env vars instead of erroring
    )


@lru_cache
def get_settings() -> Settings:
    """
    Returns a cached Settings instance.

    Why @lru_cache instead of just instantiating Settings() at module load
    time? Two reasons:
      1. It defers reading the environment until the settings are actually
         first requested, which makes settings easy to override in tests
         (you can monkeypatch env vars before the first call).
      2. It ensures the .env file is only parsed ONCE per process, not on
         every import — this becomes a real, measurable cost once Settings
         grows to 40+ fields in later milestones.
    """
    return Settings()


# Most of the app will just do: `from app.core.config import settings`
settings = get_settings()
