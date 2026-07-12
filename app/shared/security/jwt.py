"""
JWT Manager
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone

from jose import JWTError
from jose import jwt

from app.core.settings import settings


class JWTManager:
    """
    JWT Encode / Decode Manager
    """

    @staticmethod
    def create_access_token(
        data: dict,
    ) -> str:

        payload = data.copy()

        payload["type"] = "access"

        payload["exp"] = (
            datetime.now(timezone.utc)
            + timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            )
        )

        return jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def create_refresh_token(
        data: dict,
    ) -> str:

        payload = data.copy()

        payload["type"] = "refresh"

        payload["exp"] = (
            datetime.now(timezone.utc)
            + timedelta(
                days=settings.REFRESH_TOKEN_EXPIRE_DAYS
            )
        )

        return jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    @staticmethod
    def decode_token(
        token: str,
    ) -> dict:

        try:

            return jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[
                    settings.JWT_ALGORITHM
                ],
            )

        except JWTError as exc:

            raise ValueError(
                "Invalid or expired token."
            ) from exc