"""
JWT Service
"""

from app.shared.security import JWTManager

from app.auth.enums import TokenType


class JWTService:
    """
   JWT Service
    """

    @staticmethod
    def create_access_token(
        user_id: int,
        email: str,
    ) -> str:
        """
        Generate Access Token
        """

        payload = {
            "user_id": user_id,
            "email": email,
            "type": TokenType.ACCESS.value,
        }

        return JWTManager.create_access_token(
            payload
        )

    @staticmethod
    def create_refresh_token(
        user_id: int,
    ) -> str:
        """
        Generate Refresh Token
        """

        payload = {
            "user_id": user_id,
            "type": TokenType.REFRESH.value,
        }

        return JWTManager.create_refresh_token(
            payload
        )

    @staticmethod
    def decode_token(
        token: str,
    ) -> dict:
        """
        Decode JWT Token
        """

        return JWTManager.decode_token(
            token
        )