"""
Session Repository
"""


from app.shared.database.executor import (
    execute_one,
    execute_insert,
)

from app.auth.sql.session_queries import (
    CREATE_SESSION_QUERY,
    GET_SESSION_QUERY,
    LOGOUT_SESSION_QUERY,
)


class SessionRepository:


    @staticmethod
    def create_session(
        data: dict,
    ):

        return execute_one(
            CREATE_SESSION_QUERY,
            data,
        )


    @staticmethod
    def get_session(
        refresh_token: str,
    ):

        return execute_one(
            GET_SESSION_QUERY,
            {
                "refresh_token": refresh_token
            },
        )


    @staticmethod
    def logout(
        refresh_token: str,
    ):

        return execute_insert(
            LOGOUT_SESSION_QUERY,
            {
                "refresh_token": refresh_token
            },
        )