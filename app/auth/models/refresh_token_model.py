"""
Refresh Token Model

Represents refresh_tokens table.
"""


from dataclasses import dataclass
from datetime import datetime



@dataclass
class RefreshTokenModel:


    id: int | None = None


    user_id: int = 0



    token: str = ""



    expires_at: datetime | None = None



    revoked: bool = False



    revoked_at: datetime | None = None



    created_at: datetime | None = None


    updated_at: datetime | None = None