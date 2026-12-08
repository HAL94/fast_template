from typing import ClassVar

from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfigSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(env_prefix="APP_", extra="ignore", env_file=".env")

    env: str = "prod"
    port: int = 8000
    host: str = "localhost"


class PostgresSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(env_prefix="PG_", extra="ignore", env_file=".env")

    user: str
    pw: str
    server: str
    port: str
    db: str


class JwtSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(env_prefix="JWT_", extra="ignore", env_file=".env")

    secret: str
    access_token_expire_minutes: int = 30
    refresh_token_expire_minutes: int = 60 * 24 * 7
    algorithm: str = "HS256"


class RedisSettings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_prefix="REDIS_", extra="ignore", env_file=".env"
    )
    server: str


class Settings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    app: AppConfigSettings = AppConfigSettings()
    postgres: PostgresSettings = PostgresSettings()
    jwt: JwtSettings = JwtSettings()
    redis: RedisSettings = RedisSettings()


settings = Settings()


def get_settings() -> Settings:
    global settings  # noqa: PLW0603
    if settings is None:
        settings = Settings()
    return settings
