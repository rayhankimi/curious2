from functools import lru_cache

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppMeta(BaseModel):
    title: str = "Arial"
    version: str = "0.1.0"
    environment: str = "development"
    api_prefix: str = "/api"


class DatabaseConfig(BaseModel):
    uri: str = ""
    echo: bool = False


class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )

    app: AppMeta = AppMeta()
    db: DatabaseConfig = DatabaseConfig()


@lru_cache(maxsize=1)
def get_settings() -> AppConfig:
    return AppConfig()