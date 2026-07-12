"""
Refresh Token Repository
"""


from app.shared.database.executor import (
    execute_one,
    execute_insert,
)

from app.auth.sql.refresh_token_queries import (
    CREATE_REFRESH_TOKEN_QUERY,
    GET_REFRESH_TOKEN_QUERY,
    REVOKE_REFRESH_TOKEN_QUERY,
    DELETE_USER_REFRESH_TOKENS_QUERY,
)


class RefreshTokenRepository:


    @staticmethod
    def create(
        data: dict,
    ):

        return execute_one(
            CREATE_REFRESH_TOKEN_QUERY,
            data,
        )


    @staticmethod
    def get(
        token: str,
    ):

        return execute_one(
            GET_REFRESH_TOKEN_QUERY,
            {
                "token": token
            },
        )


    @staticmethod
    def revoke(
        token: str,
    ):

        return execute_insert(
            REVOKE_REFRESH_TOKEN_QUERY,
            {
                "token": token
            },
        )


    @staticmethod
    def delete_user_tokens(
        user_id: int,
    ):

        return execute_insert(
            DELETE_USER_REFRESH_TOKENS_QUERY,
            {
                "user_id": user_id
            },
        )