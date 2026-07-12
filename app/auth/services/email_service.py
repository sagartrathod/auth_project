"""
Email Service
"""

import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.core.config import settings


class EmailService:

    @staticmethod
    def send_email(
        email: str,
        subject: str,
        body: str,
    ) -> bool:

        try:
            message = MIMEMultipart()

            message["From"] = (
                f"{settings.EMAIL_FROM_NAME} "
                f"<{settings.EMAIL_FROM}>"
            )

            message["To"] = email
            message["Subject"] = subject

            message.attach(
                MIMEText(body, "plain")
            )

            with smtplib.SMTP(
                settings.SMTP_HOST,
                settings.SMTP_PORT,
            ) as server:

                server.starttls()

                server.login(
                    settings.SMTP_USERNAME,
                    settings.SMTP_PASSWORD,
                )

                server.send_message(message)

            return True

        except Exception as exc:
            print(f"Email Error: {exc}")
            return False

    @staticmethod
    def send_verification_email(
        email: str,
        otp: str,
    ) -> bool:

        return EmailService.send_email(
            email=email,
            subject="Verify Your Email",
            body=(
                f"Welcome!\n\n"
                f"Your verification OTP is: {otp}\n\n"
                f"This OTP is valid for "
                f"{settings.OTP_EXPIRE_MINUTES} minutes."
            ),
        )

    @staticmethod
    def send_reset_password_email(
        email: str,
        otp: str,
    ) -> bool:

        return EmailService.send_email(
            email=email,
            subject="Reset Password",
            body=(
                f"Your password reset OTP is: {otp}\n\n"
                f"This OTP is valid for "
                f"{settings.OTP_EXPIRE_MINUTES} minutes."
            ),
        )