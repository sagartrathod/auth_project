"""
Authentication Service
"""

from app.auth.repositories import (
    AuthRepository,
    OTPRepository,
)
from app.auth.services.password_service import PasswordManager
from app.auth.services.jwt_service import JWTService
from app.auth.services.otp_service import OTPService
from app.auth.services.email_service import EmailService

from app.auth.exceptions import (
    UserAlreadyExistsException,
    InvalidCredentialsException,
)


class AuthService:
    """
    Authentication Service
    """

    def __init__(self):
        self.repository = AuthRepository()
        self.otp_repository = OTPRepository()

    # =====================================================
    # Register
    # =====================================================

    def register(self, data):
        """
        Register new user.
        """

        existing_user = self.repository.get_user_by_email(
            data.email
        )

        if existing_user:
            raise UserAlreadyExistsException()

        password_hash = PasswordManager.hash_password(
            data.password
        )

        user = self.repository.create_user(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
            password_hash=password_hash,
        )

        otp = OTPService.generate()

        self.otp_repository.create_otp(
            {
                "user_id": user["id"],
                "otp_code": otp,
                "otp_type": "VERIFY_EMAIL",
                "expires_at": OTPService.expiry_time(),
            }
        )

        EmailService.send_email(
            email=data.email,
            subject="Verify your Email",
            body=f"Your verification OTP is {otp}",
        )

        return user

    # =====================================================
    # Login
    # =====================================================

    def login(self, data):
        """
        Login user.
        """

        user = self.repository.get_user_by_email(
            data.email
        )

        if not user:
            raise InvalidCredentialsException()

        if not PasswordManager.verify_password(
            data.password,
            user["password_hash"],
        ):
            raise InvalidCredentialsException()

        access_token = JWTService.create_access_token(
            user["id"],
            user["email"],
        )

        refresh_token = JWTService.create_refresh_token(
            user["id"],
        )

        return {
            "user": {
                "id": user["id"],
                "first_name": user["first_name"],
                "last_name": user["last_name"],
                "email": user["email"],
                "is_verified": user["is_verified"],
                "is_active": user["is_active"],
            },
            "access_token": access_token,
            "refresh_token": refresh_token,
        }

    # =====================================================
    # Verify Email
    # =====================================================

    def verify_email(
        self,
        data,
    ):
        """
        Verify Email
        """

        user = self.repository.get_user_by_email(
            data.email
        )

        if not user:
            raise InvalidCredentialsException(
                "User not found."
            )

        otp_record = self.otp_repository.verify_otp(
            user_id=user["id"],
            otp_code=data.otp,
            otp_type="VERIFY_EMAIL",
        )

        if not otp_record:
            raise InvalidCredentialsException(
                "Invalid or expired OTP."
            )

        self.repository.verify_email(
            data.email
        )

        self.otp_repository.mark_used(
            otp_record["id"]
        )

        return {
            "message": "Email verified successfully."
        }


    def change_password(
        self,
        user_id: int,
        current_password: str,
        new_password: str,
    ):

        user = self.repository.get_user_by_id(user_id)

        if not user:
            raise UnauthorizedException("User not found.")

        if not PasswordManager.verify_password(
            current_password,
            user["password_hash"],
        ):
            raise BadRequestException(
                "Current password is incorrect."
            )

        if PasswordManager.verify_password(
            new_password,
            user["password_hash"],
        ):
            raise BadRequestException(
                "New password cannot be same as current password."
            )

        hashed_password = PasswordManager.hash_password(
            new_password
        )

        self.repository.update_password(
            user_id=user["id"],
            password_hash=hashed_password,
        )

        return {
            "message": "Password changed successfully."
        }

    def reset_password(
        self,
        email: str,
        otp: str,
        new_password: str,
    ):
        """
        Reset password
        """

        user = self.repository.get_user_by_email(
            email
        )

        if not user:
            raise InvalidCredentialsException(
                "User not found."
            )

        otp_record = self.otp_repository.verify_otp(
            user_id=user["id"],
            otp_code=otp,
            otp_type="RESET_PASSWORD",
        )

        if not otp_record:
            raise InvalidCredentialsException(
                "Invalid or expired OTP."
            )

        password_hash = PasswordManager.hash_password(
            new_password
        )

        self.repository.update_password(
            user_id=user["id"],
            password_hash=password_hash,
        )

        self.otp_repository.mark_used(
            otp_record["id"]
        )

        return {
            "message": "Password reset successfully."
        }

    # =====================================================
    # Forgot Password
    # =====================================================

    def forgot_password(
        self,
        email: str,
    ):
        """
        Send password reset OTP.
        """

        user = self.repository.get_user_by_email(
            email
        )

        if not user:
            raise InvalidCredentialsException(
                "User not found."
            )

        # Remove expired OTPs (optional)
        self.otp_repository.delete_expired()

        otp = OTPService.generate()

        self.otp_repository.create_otp(
            {
                "user_id": user["id"],
                "otp_code": otp,
                "otp_type": "RESET_PASSWORD",
                "expires_at": OTPService.expiry_time(),
            }
        )

        EmailService.send_email(
            email=email,
            subject="Reset Password OTP",
            body=f"""
    Your password reset OTP is:

    {otp}

    This OTP will expire in 10 minutes.
    """,
        )

        return {
            "message": "Password reset OTP sent successfully."
        }