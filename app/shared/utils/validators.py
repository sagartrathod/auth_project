"""
Common Validators
"""

import re


EMAIL_PATTERN = (
    r"^[a-zA-Z0-9._%+-]+"
    r"@[a-zA-Z0-9.-]+"
    r"\.[a-zA-Z]{2,}$"
)


PHONE_PATTERN = (
    r"^[6-9]\d{9}$"
)


def validate_email(
    email: str,
) -> bool:

    return bool(
        re.match(
            EMAIL_PATTERN,
            email,
        )
    )


def validate_phone(
    phone: str,
) -> bool:

    return bool(
        re.match(
            PHONE_PATTERN,
            phone,
        )
    )


def validate_password_strength(
    password: str,
) -> bool:

    if len(password) < 8:
        return False

    if not re.search(
        r"[A-Z]",
        password,
    ):
        return False

    if not re.search(
        r"[a-z]",
        password,
    ):
        return False

    if not re.search(
        r"\d",
        password,
    ):
        return False

    if not re.search(
        r"[@$!%*?&]",
        password,
    ):
        return False

    return True