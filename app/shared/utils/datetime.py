"""
Datetime Utilities
"""

from datetime import datetime
from datetime import timezone
from datetime import timedelta


def current_datetime():

    return datetime.now(
        timezone.utc
    )


def add_minutes(
    minutes: int,
):

    return (
        current_datetime()
        + timedelta(
            minutes=minutes
        )
    )


def add_days(
    days: int,
):

    return (
        current_datetime()
        + timedelta(
            days=days
        )
    )


def is_expired(
    expiry_time: datetime,
) -> bool:

    return (
        current_datetime()
        > expiry_time
    )