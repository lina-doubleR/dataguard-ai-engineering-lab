"""CSV data analysis engine for DataGuard."""

from pathlib import Path
from typing import Any

import pandas as pd

from dataguard.validators import (
    is_missing,
    is_valid_email,
    validate_age,
)


def analyze_csv(file_path: str | Path) -> dict[str, Any]:
    """Analyze a CSV file and return a structured quality report."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Expected a file, got: {path}")

    if path.suffix.lower() != ".csv":
        raise ValueError(f"Expected a CSV file, got: {path.suffix}")

    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError as error:
        raise ValueError("CSV file is empty") from error

    if len(df.columns) == 0:
        raise ValueError("CSV file has no columns")

    missing_values = {
        str(column): int(df[column].isna().sum()) for column in df.columns
    }

    duplicate_rows = int(df.duplicated().sum())

    invalid_emails = []
    if "email" in df.columns:
        for row_number, value in enumerate(df["email"], start=2):
            if not is_missing(value) and not is_valid_email(value):
                invalid_emails.append(
                    {
                        "row": row_number,
                        "value": str(value),
                    }
                )

    age_issues = []
    if "age" in df.columns:
        for row_number, value in enumerate(df["age"], start=2):
            errors = validate_age(value)

            if errors:
                age_issues.append(
                    {
                        "row": row_number,
                        "value": None if is_missing(value) else str(value),
                        "errors": errors,
                    }
                )

    missing_total = sum(missing_values.values())

    issue_count = missing_total + duplicate_rows + len(invalid_emails) + len(age_issues)

    return {
        "file_name": path.name,
        "total_rows": int(len(df)),
        "total_columns": int(len(df.columns)),
        "columns": [str(column) for column in df.columns],
        "missing_values": missing_values,
        "missing_total": missing_total,
        "duplicate_rows": duplicate_rows,
        "invalid_emails": invalid_emails,
        "age_issues": age_issues,
        "total_issues": issue_count,
        "quality_status": "PASS" if issue_count == 0 else "WARNING",
    }
