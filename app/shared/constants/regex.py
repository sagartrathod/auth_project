"""
Regular expression patterns.
"""

EMAIL_REGEX = (
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)

PASSWORD_REGEX = (
    r"^(?=.*[a-z])"
    r"(?=.*[A-Z])"
    r"(?=.*\d)"
    r"(?=.*[@$!%*?&])"
    r"[A-Za-z\d@$!%*?&]{8,}$"
)

MOBILE_REGEX = r"^[6-9]\d{9}$"

USERNAME_REGEX = r"^[a-zA-Z0-9_.]{3,30}$"

OTP_REGEX = r"^\d{6}$"