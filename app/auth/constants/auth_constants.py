"""
Authentication Constants
"""


# User Status

USER_ACTIVE = True

USER_INACTIVE = False


# Authentication Types

AUTH_TYPE_PASSWORD = (
    "password"
)

AUTH_TYPE_GOOGLE = (
    "google"
)

AUTH_TYPE_GITHUB = (
    "github"
)


# Password Rules

MIN_PASSWORD_LENGTH = 8

MAX_PASSWORD_LENGTH = 128


# Login

MAX_LOGIN_ATTEMPTS = 5

LOGIN_BLOCK_TIME_MINUTES = 30


# Account

DEFAULT_USER_ROLE = (
    "user"
)


# Token

BEARER_PREFIX = (
    "Bearer"
)