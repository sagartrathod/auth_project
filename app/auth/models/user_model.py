"""
User Model

Represents users table.
"""


from dataclasses import dataclass
from datetime import datetime
from uuid import UUID



@dataclass
class UserModel:


    id: int | None = None


    uuid: UUID | None = None



    first_name: str = ""


    last_name: str = ""


    email: str = ""


    password_hash: str | None = None



    # Email verification

    is_verified: bool = False


    verified_at: datetime | None = None



    # Account status

    status: str = "pending_verification"


    is_active: bool = True



    # Login tracking

    last_login_at: datetime | None = None


    failed_login_attempts: int = 0


    locked_until: datetime | None = None



    # Audit

    created_at: datetime | None = None


    updated_at: datetime | None = None


    deleted_at: datetime | None = None