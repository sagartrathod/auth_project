"""
Application Logger

Centralized logging configuration for the application.
"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.core.settings import settings


# =============================================================================
# Create Logs Directory
# =============================================================================

log_directory = Path("logs")
log_directory.mkdir(parents=True, exist_ok=True)


# =============================================================================
# Log Format
# =============================================================================

LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)-8s | "
    "%(name)s | "
    "%(filename)s:%(lineno)d | "
    "%(message)s"
)

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


# =============================================================================
# Configure Root Logger
# =============================================================================

logging.basicConfig(
    level=getattr(
        logging,
        settings.LOG_LEVEL.upper(),
        logging.INFO,
    ),
    format=LOG_FORMAT,
    datefmt=DATE_FORMAT,
    handlers=[
        logging.StreamHandler(),
        RotatingFileHandler(
            filename=settings.LOG_FILE,
            maxBytes=10 * 1024 * 1024,   # 10 MB
            backupCount=5,
            encoding="utf-8",
        ),
    ],
)


# =============================================================================
# Application Logger
# =============================================================================

logger = logging.getLogger(settings.APP_NAME)

logger.setLevel(
    getattr(
        logging,
        settings.LOG_LEVEL.upper(),
        logging.INFO,
    )
)

logger.propagate = False


# =============================================================================
# Prevent Duplicate Handlers
# =============================================================================

if not logger.handlers:

    formatter = logging.Formatter(
        fmt=LOG_FORMAT,
        datefmt=DATE_FORMAT,
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = RotatingFileHandler(
        filename=settings.LOG_FILE,
        maxBytes=10 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)


# =============================================================================
# Helper Functions
# =============================================================================

def get_logger(name: str) -> logging.Logger:
    """
    Return a named logger.

    Example:
        logger = get_logger(__name__)
    """
    return logging.getLogger(name)