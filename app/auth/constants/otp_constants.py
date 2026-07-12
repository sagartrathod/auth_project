"""
OTP Constants
"""


# OTP Configuration

OTP_LENGTH = 6

OTP_EXPIRY_MINUTES = 10


# OTP Types

OTP_EMAIL_VERIFY = (
    "email_verification"
)

OTP_PASSWORD_RESET = (
    "password_reset"
)


OTP_LOGIN = (
    "login"
)


# OTP Attempts

MAX_OTP_ATTEMPTS = 5


# OTP Messages

OTP_DIGITS_ONLY = True