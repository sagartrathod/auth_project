"""
User Account Status Enum
"""

from enum import Enum


class UserStatus(str, Enum):

    ACTIVE = (
        "active"
    )

    INACTIVE = (
        "inactive"
    )

    BLOCKED = (
        "blocked"
    )

    PENDING_VERIFICATION = (
        "pending_verification"
    )

    DELETED = (
        "deleted"
    )