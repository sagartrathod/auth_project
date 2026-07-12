"""
Application Settings

Loads all environment variables from .env file.
"""

from functools import lru_cache

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):

    # ==========================================================
    # Application
    # ==========================================================

    APP_NAME: str = "Authentication Service"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"
    DEBUG: bool = True

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    API_PREFIX: str = "/api/v1"


    # ==========================================================
    # Database
    # ==========================================================

    DB_HOST: str
    DB_PORT: int

    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    DATABASE_URL: str



    # ==========================================================
    # JWT
    # ==========================================================

    JWT_SECRET_KEY: str

    JWT_ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    REFRESH_TOKEN_EXPIRE_DAYS: int = 7



    # ==========================================================
    # Password
    # ==========================================================

    PASSWORD_HASH_ALGORITHM: str = "bcrypt"



    # ==========================================================
    # OTP
    # ==========================================================

    OTP_LENGTH: int = 6

    OTP_EXPIRE_MINUTES: int = 10

    OTP_MAX_ATTEMPTS: int = 5



    # ==========================================================
    # Email SMTP
    # ==========================================================

    SMTP_HOST: str

    SMTP_PORT: int

    SMTP_USERNAME: str

    SMTP_PASSWORD: str

    EMAIL_FROM: str

    EMAIL_FROM_NAME: str



    # ==========================================================
    # Redis
    # ==========================================================

    REDIS_HOST: str = "localhost"

    REDIS_PORT: int = 6379

    REDIS_DB: int = 0

    REDIS_PASSWORD: str | None = None

    REDIS_URL: str



    # ==========================================================
    # CORS
    # ==========================================================

    ALLOWED_ORIGINS: str = "*"



    # ==========================================================
    # Logging
    # ==========================================================

    LOG_LEVEL: str = "INFO"

    LOG_FILE: str = "logs/app.log"



    # ==========================================================
    # Security
    # ==========================================================

    MAX_LOGIN_ATTEMPTS: int = 5

    ACCOUNT_LOCK_MINUTES: int = 30



    # ==========================================================
    # Session
    # ==========================================================

    SESSION_EXPIRE_DAYS: int = 30



    # ==========================================================
    # Files
    # ==========================================================

    UPLOAD_DIR: str = "uploads"



    # ==========================================================
    # Timezone
    # ==========================================================

    TIMEZONE: str = "Asia/Kolkata"



    model_config = SettingsConfigDict(

        env_file=".env",

        case_sensitive=True,

        extra="ignore",

    )



@lru_cache
def get_settings() -> Settings:

    return Settings()



settings = get_settings()