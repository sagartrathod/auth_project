"""
OTP Schemas
"""

from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field


class OTPVerifyRequest(BaseModel):

    email: EmailStr

    otp: str = Field(
        ...,
        min_length=6,
        max_length=6,
    )


class OTPResponse(BaseModel):

    message: str

    expires_in: int


class ForgotPasswordOTPRequest(BaseModel):

    email: EmailStr


class ResetPasswordOTPRequest(BaseModel):

    email: EmailStr

    otp: str

    new_password: str