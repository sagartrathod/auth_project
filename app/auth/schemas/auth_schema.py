"""
Authentication Request Schemas
"""

from pydantic import BaseModel, EmailStr, Field


# =====================================================
# Register
# =====================================================

class RegisterRequest(BaseModel):

    first_name: str = Field(
        min_length=2,
        max_length=50
    )

    last_name: str = Field(
        min_length=2,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )



# =====================================================
# Login
# =====================================================

class LoginRequest(BaseModel):

    email: EmailStr

    password: str



# =====================================================
# Change Password
# =====================================================

class ChangePasswordRequest(BaseModel):

    current_password: str

    new_password: str = Field(
        min_length=8,
        max_length=128
    )



# =====================================================
# Forgot Password
# =====================================================

class ForgotPasswordRequest(BaseModel):
    email: EmailStr



# =====================================================
# Reset Password
# =====================================================

class ResetPasswordRequest(BaseModel):

    email: EmailStr

    otp: str = Field(
        min_length=6,
        max_length=6
    )

    new_password: str = Field(
        min_length=8,
        max_length=128
    )



# =====================================================
# Verify Email
# =====================================================

class VerifyEmailRequest(BaseModel):

    email: EmailStr

    otp: str = Field(
        min_length=6,
        max_length=6
    )



# =====================================================
# Resend OTP
# =====================================================

class ResendOTPRequest(BaseModel):

    email: EmailStr