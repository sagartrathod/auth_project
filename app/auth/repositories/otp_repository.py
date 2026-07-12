"""
OTP Repository
"""

from app.shared.database.executor import (
    execute_one,
    execute_insert,
)

from app.auth.sql.otp_queries import (
    CREATE_OTP_QUERY,
    GET_ACTIVE_OTP_QUERY,
    VERIFY_OTP_QUERY,
    MARK_OTP_USED_QUERY,
    DELETE_EXPIRED_OTP_QUERY,
)


class OTPRepository:

    @staticmethod
    def create_otp(data: dict):
        return execute_one(
            CREATE_OTP_QUERY,
            data,
        )

    @staticmethod
    def get_active_otp(
        user_id: int,
        otp_type: str,
    ):
        return execute_one(
            GET_ACTIVE_OTP_QUERY,
            {
                "user_id": user_id,
                "otp_type": otp_type,
            },
        )

    @staticmethod
    def verify_otp(
        user_id: int,
        otp_code: str,
        otp_type: str,
    ):
        return execute_one(
            VERIFY_OTP_QUERY,
            {
                "user_id": user_id,
                "otp_code": otp_code,
                "otp_type": otp_type,
            },
        )

    @staticmethod
    def mark_used(
        otp_id: int,
    ):
        execute_insert(
            MARK_OTP_USED_QUERY,
            {
                "otp_id": otp_id,
            },
        )

    @staticmethod
    def delete_expired():
        execute_insert(
            DELETE_EXPIRED_OTP_QUERY,
            {},
        )