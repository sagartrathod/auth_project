"""
Token Utilities
"""

import secrets
import string


class TokenManager:

    @staticmethod
    def generate_otp(
        length: int = 6,
    ) -> str:

        digits = string.digits

        return "".join(
            secrets.choice(digits)
            for _ in range(length)
        )

    @staticmethod
    def generate_token(
        length: int = 64,
    ) -> str:

        return secrets.token_urlsafe(length)