"""
Base Exception Classes

Common exceptions used across the application.
"""

from typing import Any


class AppException(Exception):
    """
    Base application exception.
    """

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        error_code: str = "APP_ERROR",
        details: Any | None = None,
    ) -> None:
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        self.details = details

        super().__init__(message)

    def to_dict(self) -> dict:
        return {
            "success": False,
            "error": {
                "code": self.error_code,
                "message": self.message,
                "details": self.details,
            },
        }


class ValidationException(AppException):
    """
    Request validation failed.
    """

    def __init__(
        self,
        message: str = "Validation failed.",
        details: Any | None = None,
    ) -> None:
        super().__init__(
            message=message,
            status_code=422,
            error_code="VALIDATION_ERROR",
            details=details,
        )


class DatabaseException(AppException):
    """
    Database operation failed.
    """

    def __init__(
        self,
        message: str = "Database operation failed.",
        details: Any | None = None,
    ) -> None:
        super().__init__(
            message=message,
            status_code=500,
            error_code="DATABASE_ERROR",
            details=details,
        )


class NotFoundException(AppException):
    """
    Resource not found.
    """

    def __init__(
        self,
        message: str = "Resource not found.",
    ) -> None:
        super().__init__(
            message=message,
            status_code=404,
            error_code="NOT_FOUND",
        )


class UnauthorizedException(AppException):
    """
    Authentication required.
    """

    def __init__(
        self,
        message: str = "Unauthorized.",
    ) -> None:
        super().__init__(
            message=message,
            status_code=401,
            error_code="UNAUTHORIZED",
        )


class ForbiddenException(AppException):
    """
    User has no permission.
    """

    def __init__(
        self,
        message: str = "Forbidden.",
    ) -> None:
        super().__init__(
            message=message,
            status_code=403,
            error_code="FORBIDDEN",
        )


class ConflictException(AppException):
    """
    Duplicate resource.
    """

    def __init__(
        self,
        message: str = "Resource already exists.",
    ) -> None:
        super().__init__(
            message=message,
            status_code=409,
            error_code="CONFLICT",
        )