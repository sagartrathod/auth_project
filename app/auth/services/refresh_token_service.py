"""
Refresh Token Service
"""


from app.auth.services import (
    JWTService,
)



class RefreshTokenService:



    @staticmethod
    def generate(
        user_id: int,
    ):

        return (
            JWTService
            .create_refresh_token(
                user_id
            )
        )



    @staticmethod
    def validate(
        token: str,
    ):

        payload = (
            JWTService
            .decode_token(
                token
            )
        )


        return payload