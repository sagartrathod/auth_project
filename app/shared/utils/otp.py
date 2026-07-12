"""
OTP Utility Functions
"""

import random


def generate_numeric_otp(
    length: int = 6,
) -> str:
    """
    Generate numeric OTP.
    """

    start = 10 ** (length - 1)

    end = (10 ** length) - 1

    return str(
        random.randint(
            start,
            end,
        )
    )


def validate_otp_length(
    otp: str,
    length: int = 6,
) -> bool:

    return (
        otp.isdigit()
        and len(otp) == length
    )