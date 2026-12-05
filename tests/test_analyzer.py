
"""Tests for DataGuard CSV analyzer."""

import pytest

from dataguard.analyzer import analyze_csv


def test_analyze_valid_csv(tmp_path):
    csv_file = tmp_path / "valid.csv"
    csv_file.write_text(
        "name,age,email\nAlex,20,alex@mail.com\nAnna,25,anna@mail.com\n",
        encoding="utf-8",
    )

    result = analyze_csv(str(csv_file))

    assert result["total_rows"] == 2
    assert result["total_columns"] == 3


def test_analyze_csv_with_missing_values(tmp_path):
    csv_file = tmp_path / "missing.csv"
    csv_file.write_text(
        "name,age,email\nAlex,,alex@mail.com\n",
        encoding="utf-8",
    )

    result = analyze_csv(str(csv_file))

    assert result["total_issues"] > 0


def test_analyze_csv_with_duplicate_rows(tmp_path):
    csv_file = tmp_path / "duplicates.csv"
    csv_file.write_text(
        "name,age,email\nAlex,20,alex@mail.com\nAlex,20,alex@mail.com\n",
        encoding="utf-8",
    )

    result = analyze_csv(str(csv_file))

    assert result["total_issues"] > 0


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        analyze_csv("this_file_does_not_exist.csv")
