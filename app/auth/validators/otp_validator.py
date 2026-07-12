"""
OTP Validation Rules
"""


from datetime import datetime



class OTPValidator:


    OTP_LENGTH = 6



    @classmethod
    def validate_format(
        cls,
        otp: str,
    ) -> bool:
        """
        Check OTP format.
        """


        return (
            otp.isdigit()
            and len(otp)
            == cls.OTP_LENGTH
        )



    @classmethod
    def validate_expiry(
        cls,
        expires_at: datetime,
    ) -> bool:
        """
        Check OTP expiration.
        """

        return (
            datetime.utcnow()
            <
            expires_at.replace(
                tzinfo=None
            )
        )