"""
JWT Token Schemas
"""

from pydantic import BaseModel, Field



# ======================================================
# Token Response
# ======================================================

class TokenResponse(
    BaseModel
):

    access_token: str

    refresh_token: str

    token_type: str = "bearer"

    expires_in: int | None = None



# ======================================================
# Refresh Token Request
# ======================================================

class RefreshTokenRequest(
    BaseModel
):

    refresh_token: str = Field(
        ...,
        min_length=20,
        description="JWT refresh token"
    )