"""
Email Utility Functions
"""

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib

from app.core.settings import settings


def send_email(
    receiver_email: str,
    subject: str,
    body: str,
):

    message = MIMEMultipart()

    message["From"] = settings.EMAIL_FROM
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(
        MIMEText(
            body,
            "html",
        )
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