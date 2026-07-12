"""
Authentication Domain Exceptions
"""


from app.shared.exceptions import (
    AppException,
)


# =====================================================
# User Exceptions
# =====================================================


class UserAlreadyExistsException(
    AppException
):
    """
    Raised when email already exists.
    """

    def __init__(
        self,
        message: str = "User already exists.",
    ):

        super().__init__(
            message=message,
            status_code=409,
            error_code="USER_ALREADY_EXISTS",
        )



class UserNotFoundException(
    AppException
):
    """
    Raised when user not found.
    """

    def __init__(
        self,
        message: str = "User not found.",
    ):

        super().__init__(
            message=message,
            status_code=404,
            error_code="USER_NOT_FOUND",
        )



# =====================================================
# Authentication Exceptions
# =====================================================


class InvalidCredentialsException(
    AppException
):
    """
    Wrong email/password.
    """

    def __init__(
        self,
        message: str = "Invalid email or password.",
    ):

        super().__init__(
            message=message,
            status_code=401,
            error_code="INVALID_CREDENTIALS",
        )



class InvalidTokenException(
    AppException
):
    """
    Invalid JWT token.
    """

    def __init__(
        self,
        message: str = "Invalid or expired token.",
    ):

        super().__init__(
            message=message,
            status_code=401,
            error_code="INVALID_TOKEN",
        )



class InvalidRefreshTokenException(
    AppException
):
    """
    Invalid refresh token.
    """

    def __init__(
        self,
        message: str = "Invalid refresh token.",
    ):

        super().__init__(
            message=message,
            status_code=401,
            error_code="INVALID_REFRESH_TOKEN",
        )



# =====================================================
# OTP Exceptions
# =====================================================


class OTPException(
    AppException
):
    """
    General OTP failure.
    """

    def __init__(
        self,
        message: str = "Invalid OTP.",
    ):

        super().__init__(
            message=message,
            status_code=400,
            error_code="INVALID_OTP",
        )



class OTPExpiredException(
    AppException
):
    """
    OTP expired.
    """

    def __init__(
        self,
        message: str = "OTP expired.",
    ):

        super().__init__(
            message=message,
            status_code=400,
            error_code="OTP_EXPIRED",
        )



# =====================================================
# Email Verification
# =====================================================


class EmailNotVerifiedException(
    AppException
):
    """
    Email verification required.
    """

    def __init__(
        self,
        message: str = "Email verification required.",
    ):

        super().__init__(
            message=message,
            status_code=403,
            error_code="EMAIL_NOT_VERIFIED",
        )



# =====================================================
# Password Exceptions
# =====================================================


class PasswordMismatchException(
    AppException
):
    """
    Old password mismatch.
    """

    def __init__(
        self,
        message: str = "Old password is incorrect.",
    ):

        super().__init__(
            message=message,
            status_code=400,
            error_code="PASSWORD_MISMATCH",
        )

class AccountInactiveException(
    AppException
):
    """
    User account disabled.
    """

    def __init__(
        self,
        message: str = "Account is inactive.",
    ):

        super().__init__(
            message=message,
            status_code=403,
            error_code="ACCOUNT_INACTIVE",
        )



class UnauthorizedException(
    AppException
):
    """
    Unauthorized request.
    """

    def __init__(
        self,
        message: str = "Unauthorized access.",
    ):

        super().__init__(
            message=message,
            status_code=401,
            error_code="UNAUTHORIZED",
        )