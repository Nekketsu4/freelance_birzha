from pydantic import AliasChoices, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class PostgresqlSettings(BaseSettings):
    """Настройки базы данных"""

    user: str
    password: str
    host: str
    port: int
    db_name: str = Field(
        alias="db",
        validation_alias=AliasChoices("db", "postgres_db"),
    )

    echo: bool = Field(default=False, description="Вывод SQL запросов в лог")

    @property
    def async_dsn(self) -> str:
        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:" f"{self.port}/{self.db_name}"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="postgres_",
        extra="ignore",
    )


db_settings = PostgresqlSettings()


class Settings(BaseSettings):
    API_APP_NAME: str
    DESCRIPTION: str
    VERSION: str
    DEBUG: bool = Field(default=False)
    allowed_hosts: list[str] = Field(
        default=["localhost", "127.0.0.1"],
    )

    SECRET_KEY: str

    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_DAYS: int
    RESET_PASSWORD_TOKEN_EXPIRE_DAYS: int

    db: PostgresqlSettings = db_settings

    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USER: str
    SMTP_PASSWORD: str
    DOMAIN: str

    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
