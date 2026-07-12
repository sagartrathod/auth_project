"""
Middleware Registration
"""

from app.shared.middleware.request_id import RequestIDMiddleware
from app.shared.middleware.request_logger import (
    RequestLoggerMiddleware,
)


def register_middlewares(app):

    app.add_middleware(RequestIDMiddleware)

    app.add_middleware(RequestLoggerMiddleware)