from app.shared.security.password import (
    PasswordManager,
)


class PasswordService:


    @staticmethod
    def hash_password(
        password: str,
    ) -> str:

        return PasswordManager.hash_password(
            password
        )


    @staticmethod
    def verify_password(
        password: str,
        hashed_password: str,
    ) -> bool:

        return PasswordManager.verify_password(
            password,
            hashed_password,
        )