"""
OTP Service
"""

import random
from datetime import datetime
from datetime import timedelta
from datetime import timezone

from app.auth.constants import (
    OTP_LENGTH,
    OTP_EXPIRY_MINUTES,
)


class OTPService:

    @staticmethod
    def generate() -> str:
        return "".join(
            random.choice("0123456789")
            for _ in range(OTP_LENGTH)
        )

    @staticmethod
    def expiry_time():
        return (
            datetime.now(timezone.utc)
            + timedelta(
                minutes=OTP_EXPIRY_MINUTES
            )
        )

    @staticmethod
    def is_expired(expires_at):
        return expires_at < datetime.now(timezone.utc)