"""
Authentication Response Schemas
"""

from datetime import datetime

from pydantic import BaseModel

from app.auth.schemas.token_schema import (
    TokenResponse,
)



# ======================================================
# Generic Response
# ======================================================

class MessageResponse(
    BaseModel
):

    message: str



# ======================================================
# User Response
# ======================================================

class UserResponse(
    BaseModel
):

    id: int

    first_name: str

    last_name: str

    email: str

    is_verified: bool

    is_active: bool

    created_at: datetime | None = None



# ======================================================
# Authentication Response
# ======================================================

class AuthResponse(
    BaseModel
):

    user: UserResponse

    tokens: TokenResponse | None = None



# ======================================================
# OTP Response
# ======================================================

class OTPResponse(
    BaseModel
):

    message: str

    expires_in: int | None = None



# ======================================================
# Password Response
# ======================================================

class PasswordResponse(
    BaseModel
):

    message: str