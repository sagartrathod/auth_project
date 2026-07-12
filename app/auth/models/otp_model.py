"""
OTP Model

Represents otp_verifications table.
"""


from dataclasses import dataclass
from datetime import datetime



@dataclass
class OTPModel:


    id: int | None = None


    user_id: int = 0


    otp_code: str = ""


    otp_type: str = ""



    expires_at: datetime | None = None



    is_used: bool = False



    verified_at: datetime | None = None



    attempt_count: int = 0



    created_at: datetime | None = None


    updated_at: datetime | None = None