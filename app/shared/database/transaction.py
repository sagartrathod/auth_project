"""
Transaction Manager

Provides automatic commit/rollback.
"""

from contextlib import contextmanager

from app.shared.database.connection import get_connection


@contextmanager
def transaction():
    """
    Database transaction.

    Example:

    with transaction() as conn:
        ...
    """

    with get_connection() as conn:

        try:

            yield conn

            conn.commit()

        except Exception:

            conn.rollback()

            raise