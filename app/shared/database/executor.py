"""
Database Executor

Centralized raw SQL execution layer.

Features:
- SELECT execution
- INSERT / UPDATE / DELETE execution
- RETURNING support
- Bulk execution
- Automatic commit
- Rollback handling
- Query execution timing
- Logging
- Exception handling
"""


from __future__ import annotations


import time
from typing import Any


from psycopg import Error
from psycopg.rows import dict_row


from app.core.logger import get_logger

from app.shared.database.connection import (
    get_connection,
)

from app.shared.exceptions import (
    DatabaseException,
)



logger = get_logger(__name__)




# ==========================================================
# SELECT MULTIPLE ROWS
# ==========================================================

def execute_query(
    query: str,
    params: dict | tuple | None = None,
) -> list[dict]:

    start = time.time()

    try:

        with get_connection() as conn:

            with conn.cursor(
                row_factory=dict_row
            ) as cursor:

                cursor.execute(
                    query,
                    params or {},
                )

                result = cursor.fetchall()


        logger.info(
            "SELECT query executed %.4fs",
            time.time() - start,
        )

        return result


    except Error as exc:

        logger.exception(
            "SELECT query failed"
        )

        raise DatabaseException(
            message="Database query failed.",
            details=str(exc),
        )




# ==========================================================
# SELECT ONE ROW
# ==========================================================

def execute_one(
    query: str,
    params: dict | tuple | None = None,
) -> dict | None:


    try:

        with get_connection() as conn:

            with conn.cursor(
                row_factory=dict_row
            ) as cursor:

                cursor.execute(
                    query,
                    params or {},
                )

                return cursor.fetchone()


    except Error as exc:

        logger.exception(
            "SELECT one failed"
        )

        raise DatabaseException(
            message="Database fetch failed.",
            details=str(exc),
        )





# ==========================================================
# RETURN SINGLE VALUE
# ==========================================================

def execute_value(
    query: str,
    params: dict | tuple | None = None,
) -> Any:


    row = execute_one(
        query,
        params,
    )


    if not row:
        return None


    return next(
        iter(row.values())
    )





# ==========================================================
# INSERT / UPDATE / DELETE
# ==========================================================

def execute_insert(
    query: str,
    params: dict | tuple | None = None,
) -> None:


    start = time.time()


    try:

        with get_connection() as conn:

            with conn.cursor() as cursor:

                cursor.execute(
                    query,
                    params or {},
                )


            conn.commit()


        logger.info(
            "Write query executed %.4fs",
            time.time() - start,
        )


    except Error as exc:


        logger.exception(
            "Write query failed"
        )


        raise DatabaseException(
            message="Database write failed.",
            details=str(exc),
        )





# ==========================================================
# INSERT RETURNING
# ==========================================================

def execute_returning(
    query: str,
    params: dict | tuple | None = None,
) -> dict | None:


    try:

        with get_connection() as conn:

            with conn.cursor(
                row_factory=dict_row
            ) as cursor:


                cursor.execute(
                    query,
                    params or {},
                )


                result = cursor.fetchone()


            conn.commit()


            return result



    except Error as exc:


        logger.exception(
            "Returning query failed"
        )


        raise DatabaseException(
            message="Database returning failed.",
            details=str(exc),
        )





# ==========================================================
# BULK EXECUTION
# ==========================================================

def execute_many(
    query: str,
    values: list[dict | tuple],
) -> None:


    try:

        with get_connection() as conn:

            with conn.cursor() as cursor:

                cursor.executemany(
                    query,
                    values,
                )


            conn.commit()



    except Error as exc:


        logger.exception(
            "Bulk execution failed"
        )


        raise DatabaseException(
            message="Bulk database operation failed.",
            details=str(exc),
        )

def execute_update(
    query: str,
    params: dict | None = None,
):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query, params or {})
            conn.commit()
            return cursor.rowcount