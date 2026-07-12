"""
Session Model

Represents user_sessions table.
"""


from dataclasses import dataclass
from datetime import datetime



@dataclass
class SessionModel:


    id: int | None = None



    user_id: int = 0



    access_token: str = ""


    refresh_token: str = ""



    ip_address: str | None = None



    user_agent: str | None = None



    device_name: str | None = None



    expires_at: datetime | None = None



    is_active: bool = True



    last_activity_at: datetime | None = None



    created_at: datetime | None = None



    logout_at: datetime | None = None