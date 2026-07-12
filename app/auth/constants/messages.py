"""
Authentication Response Messages
"""


# ==========================
# Success Messages
# ==========================

REGISTER_SUCCESS = (
    "User registered successfully."
)

LOGIN_SUCCESS = (
    "Login successful."
)

LOGOUT_SUCCESS = (
    "Logout successful."
)

PASSWORD_CHANGED = (
    "Password changed successfully."
)

PASSWORD_RESET_SUCCESS = (
    "Password reset successfully."
)

EMAIL_VERIFIED = (
    "Email verified successfully."
)

OTP_SENT = (
    "OTP sent successfully."
)

OTP_RESENT = (
    "OTP resent successfully."
)


# ==========================
# Error Messages
# ==========================

USER_ALREADY_EXISTS = (
    "User already exists."
)

USER_NOT_FOUND = (
    "User not found."
)

INVALID_CREDENTIALS = (
    "Invalid email or password."
)

INVALID_TOKEN = (
    "Invalid or expired token."
)

INVALID_REFRESH_TOKEN = (
    "Invalid refresh token."
)

INVALID_OTP = (
    "Invalid OTP."
)

OTP_EXPIRED = (
    "OTP expired."
)

OTP_LIMIT_EXCEEDED = (
    "OTP verification limit exceeded."
)

EMAIL_NOT_VERIFIED = (
    "Email verification required."
)

PASSWORD_MISMATCH = (
    "Old password does not match."
)