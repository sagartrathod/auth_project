"""
Password Security Manager
"""

from passlib.context import CryptContext


class PasswordManager:

    _pwd_context = CryptContext(
        schemes=["bcrypt"],
        deprecated="auto",
    )


    @classmethod
    def hash_password(
        cls,
        password: str,
    ) -> str:

        if not password:
            raise ValueError(
                "Password cannot be empty"
            )

        # bcrypt supports max 72 bytes
        password_bytes = password.encode("utf-8")

        if len(password_bytes) > 72:
            password = password_bytes[:72].decode(
                "utf-8",
                errors="ignore"
            )

        return cls._pwd_context.hash(
            password
        )


    @classmethod
    def verify_password(
        cls,
        plain_password: str,
        hashed_password: str,
    ) -> bool:

        if not plain_password:
            return False

        password_bytes = plain_password.encode(
            "utf-8"
        )

        if len(password_bytes) > 72:
            plain_password = password_bytes[:72].decode(
                "utf-8",
                errors="ignore"
            )


        return cls._pwd_context.verify(
            plain_password,
            hashed_password,
        )