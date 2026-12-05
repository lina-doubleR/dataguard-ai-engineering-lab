
"""Tests for DataGuard validation rules."""

from dataguard.validators import (
    is_missing,
    is_valid_email,
    validate_age,
)


def test_valid_email():
    assert is_valid_email("user@example.com") is True


def test_invalid_email():
    assert is_valid_email("invalid-email") is False


def test_email_with_spaces():
    assert is_valid_email("user name@example.com") is False


def test_missing_value():
    assert is_missing(None) is True
    assert is_missing("") is True
    assert is_missing("   ") is True


def test_not_missing_value():
    assert is_missing("Alex") is False


def test_valid_age():
    assert validate_age(25) == []


def test_negative_age():
    assert "Age cannot be negative" in validate_age(-5)


def test_suspicious_age():
    assert "Age is suspiciously high" in validate_age(200)


def test_missing_age():
    assert validate_age(None) == ["Age is missing"]


def test_non_integer_age():
    assert validate_age("abc") == ["Age must be an integer"]
