"""
Standard API Response

Provides a consistent response structure
for all API endpoints.
"""

from __future__ import annotations

from typing import Any

from fastapi.responses import JSONResponse


class ApiResponse:
    """
    Standard API Response Helper.
    """

    @staticmethod
    def success(
        message: str = "Success.",
        data: Any = None,
        status_code: int = 200,
    ) -> JSONResponse:
        """
        Success response.
        """

        return JSONResponse(
            status_code=status_code,
            content={
                "success": True,
                "message": message,
                "data": data,
            },
        )

    @staticmethod
    def created(
        message: str = "Created successfully.",
        data: Any = None,
    ) -> JSONResponse:
        """
        Resource created response.
        """

        return JSONResponse(
            status_code=201,
            content={
                "success": True,
                "message": message,
                "data": data,
            },
        )

    @staticmethod
    def error(
        message: str = "Something went wrong.",
        status_code: int = 400,
        error_code: str | None = None,
        errors: Any = None,
    ) -> JSONResponse:
        """
        Error response.
        """

        return JSONResponse(
            status_code=status_code,
            content={
                "success": False,
                "message": message,
                "error_code": error_code,
                "errors": errors,
            },
        )

    @staticmethod
    def paginated(
        *,
        message: str = "Success.",
        items: list[Any],
        page: int,
        page_size: int,
        total_records: int,
    ) -> JSONResponse:
        """
        Paginated response.
        """

        total_pages = (
            (total_records + page_size - 1)
            // page_size
        )

        return JSONResponse(
            status_code=200,
            content={
                "success": True,
                "message": message,
                "data": items,
                "pagination": {
                    "page": page,
                    "page_size": page_size,
                    "total_records": total_records,
                    "total_pages": total_pages,
                },
            },
        )

    @staticmethod
    def no_content() -> JSONResponse:
        """
        No Content response.
        """

        return JSONResponse(
            status_code=204,
            content=None,
        )