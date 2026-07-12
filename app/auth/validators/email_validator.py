"""
Email Validation Rules
"""

import re


class EmailValidator:


    EMAIL_REGEX = (
        r"^[a-zA-Z0-9._%+-]+"
        r"@[a-zA-Z0-9.-]+"
        r"\.[a-zA-Z]{2,}$"
    )


    @classmethod
    def validate(
        cls,
        email: str,
    ) -> bool:
        """
        Validate email format.
        """

        return bool(
            re.match(
                cls.EMAIL_REGEX,
                email,
            )
        )


    @classmethod
    def normalize(
        cls,
        email: str,
    ) -> str:
        """
        Normalize email.
        """

        return email.strip().lower()