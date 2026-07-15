from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT_DIR = Path(__file__).resolve().parents[3]
load_dotenv(ROOT_DIR / ".env")


class Settings(BaseSettings):
    environment: str = Field("development", env="ENVIRONMENT")
    secret_key: SecretStr = Field(..., env="SECRET_KEY")
    database_host: str = Field("db", env="DATABASE_HOST")
    database_port: int = Field(5432, env="DATABASE_PORT")
    database_user: str = Field(..., env="POSTGRES_USER")
    database_password: SecretStr = Field(..., env="POSTGRES_PASSWORD")
    database_name: str = Field(..., env="POSTGRES_DB")
    access_token_expire_minutes: int = Field(15, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    refresh_token_expire_days: int = Field(30, env="REFRESH_TOKEN_EXPIRE_DAYS")
    jwt_algorithm: str = Field("HS256", env="JWT_ALGORITHM")
    pgadmin_email: str = Field(..., env="PGADMIN_EMAIL")
    pgadmin_password: SecretStr = Field(..., env="PGADMIN_PASSWORD")

    model_config = SettingsConfigDict(
        env_file=str(ROOT_DIR / ".env"),
        case_sensitive=True,
        extra="ignore",
    )

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.database_user}:"
            f"{self.database_password.get_secret_value()}@{self.database_host}:"
            f"{self.database_port}/{self.database_name}"
        )


@lru_cache()
def get_settings() -> Settings:
    return Settings()
