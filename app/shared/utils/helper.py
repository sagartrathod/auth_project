"""
Common Helper Functions
"""

import json
from typing import Any


def convert_to_dict(
    obj: Any,
) -> dict:
    """
    Convert object to dictionary.
    """

    if hasattr(obj, "__dict__"):
        return obj.__dict__

    return dict(obj)


def remove_none_values(
    data: dict,
) -> dict:
    """
    Remove keys with None values.
    """

    return {
        key: value
        for key, value in data.items()
        if value is not None
    }


def json_encode(
    data: Any,
) -> str:
    """
    Convert object to JSON string.
    """

    return json.dumps(
        data,
        default=str,
    )


def json_decode(
    data: str,
) -> Any:
    """
    Convert JSON string to object.
    """

    return json.loads(data)