"""
User Authentication Repository
"""

from app.shared.database.executor import (
    execute_one,
    execute_returning,
    execute_insert,
)

from app.auth.sql.auth_queries import (
    CREATE_USER_QUERY,
    GET_USER_BY_EMAIL_QUERY,
    GET_USER_BY_ID_QUERY,
    UPDATE_PASSWORD_QUERY,
    VERIFY_EMAIL_QUERY,
)


class AuthRepository:
    """
    User Repository
    """

    @staticmethod
    def create_user(
        first_name: str,
        last_name: str,
        email: str,
        password_hash: str,
    ):
        return execute_returning(
            CREATE_USER_QUERY,
            {
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "password_hash": password_hash,
            },
        )

    @staticmethod
    def get_user_by_email(
        email: str,
    ):
        return execute_one(
            GET_USER_BY_EMAIL_QUERY,
            {
                "email": email,
            },
        )

    @staticmethod
    def get_user_by_id(
        user_id: int,
    ):
        return execute_one(
            GET_USER_BY_ID_QUERY,
            {
                "user_id": user_id,
            },
        )

    @staticmethod
    def update_password(
        user_id: int,
        password_hash: str,
    ):
        return execute_returning(
            UPDATE_PASSWORD_QUERY,
            {
                "user_id": user_id,
                "password_hash": password_hash,
            },
        )

    @staticmethod
    def verify_email(
        email: str,
    ):
        return execute_returning(
            VERIFY_EMAIL_QUERY,
            {
                "email": email,
            },
        )