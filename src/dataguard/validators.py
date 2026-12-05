
"""Validation rules for DataGuard."""

import re
from typing import Any


def is_valid_email(value: Any) -> bool:
    """Check whether an email address has a valid basic format."""
    if not isinstance(value, str):
        return False

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return bool(re.match(pattern, value))


def validate_age(value: Any) -> list[str]:
    """Return validation errors for an age value."""
    errors = []

    if value is None or value == "":
        return ["Age is missing"]

    try:
        age = int(value)
    except (ValueError, TypeError):
        return ["Age must be an integer"]

    if age < 0:
        errors.append("Age cannot be negative")

    if age > 120:
        errors.append("Age is suspiciously high")

    return errors


def is_missing(value: Any) -> bool:
    """Check whether a value is missing."""
    if value is None:
        return True

    if isinstance(value, str) and not value.strip():
        return True

    return False
