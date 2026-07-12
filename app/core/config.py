"""
Global configuration helpers.
"""

from app.core.settings import settings


class Config:
    APP_NAME = settings.APP_NAME
    VERSION = settings.APP_VERSION

    DEBUG = settings.DEBUG

    API_PREFIX = settings.API_PREFIX

    DATABASE_URL = settings.DATABASE_URL

    JWT_SECRET = settings.JWT_SECRET_KEY
    JWT_ALGORITHM = settings.JWT_ALGORITHM

    ACCESS_TOKEN_EXPIRE_MINUTES = (
        settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    REFRESH_TOKEN_EXPIRE_DAYS = (
        settings.REFRESH_TOKEN_EXPIRE_DAYS
    )

    REDIS_URL = settings.REDIS_URL


config = Config()