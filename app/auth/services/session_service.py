"""
Session Service
"""


from app.auth.repositories import (
    SessionRepository,
)



class SessionService:


    def __init__(self):

        self.repository = (
            SessionRepository()
        )



    def create_session(
        self,
        user_id,
        refresh_token,
    ):

        return (
            self.repository
            .create(
                user_id,
                refresh_token
            )
        )



    def revoke_session(
        self,
        user_id,
    ):

        return (
            self.repository
            .logout(
                user_id
            )
        )