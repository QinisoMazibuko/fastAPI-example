
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FastAPI interview pro"
    debug: bool = True
    database_url: str = "sqlite+aiosqlite:///./test.db"
    log_level: str = "INFO"
    pythonpath: str | None = None
    sync_database_url: str = "sqlite:///./app.db"

    # Pydantic v2 settings configuration
    model_config = SettingsConfigDict(
        case_sensitive=False,
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        env_prefix="",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()

    
