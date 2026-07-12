"""
Database Connection

Creates PostgreSQL connection pool.
"""

from contextlib import contextmanager

from psycopg_pool import ConnectionPool

from app.core.settings import settings

db_pool = ConnectionPool(
    conninfo=settings.DATABASE_URL,
    min_size=2,
    max_size=10,
    timeout=30,
    open=True,
)


@contextmanager
def get_connection():
    """
    Get database connection from pool.
    """

    with db_pool.connection() as connection:
        yield connection