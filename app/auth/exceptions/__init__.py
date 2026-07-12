"""
Authentication Exceptions Package
"""

from app.auth.exceptions.auth_exception import (
    UserAlreadyExistsException,
    UserNotFoundException,
    InvalidCredentialsException,
    InvalidTokenException,
    InvalidRefreshTokenException,
    OTPException,
    OTPExpiredException,
    EmailNotVerifiedException,
    PasswordMismatchException,
    AccountInactiveException,
    UnauthorizedException,
)


__all__ = [
    "UserAlreadyExistsException",
    "UserNotFoundException",
    "InvalidCredentialsException",
    "InvalidTokenException",
    "InvalidRefreshTokenException",
    "OTPException",
    "OTPExpiredException",
    "EmailNotVerifiedException",
    "PasswordMismatchException",
    "AccountInactiveException",
    "UnauthorizedException",
]