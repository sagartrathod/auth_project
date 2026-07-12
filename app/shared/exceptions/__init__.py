"""
Shared Exceptions

Reusable exception classes for all modules.
"""

from app.shared.exceptions.base_exception import (
    AppException,
    ValidationException,
    DatabaseException,
    NotFoundException,
    UnauthorizedException,
    ForbiddenException,
    ConflictException,
)

__all__ = [
    "AppException",
    "ValidationException",
    "DatabaseException",
    "NotFoundException",
    "UnauthorizedException",
    "ForbiddenException",
    "ConflictException",
]