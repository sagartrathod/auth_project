"""
OTP Type Enum

Defines purpose of OTP generation.
"""

from enum import Enum


class OTPType(str, Enum):

    EMAIL_VERIFICATION = (
        "email_verification"
    )

    PASSWORD_RESET = (
        "password_reset"
    )

    LOGIN_VERIFICATION = (
        "login_verification"
    )
