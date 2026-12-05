
"""Tests for the DataGuard command-line interface."""

import json

import pytest

from dataguard import cli


def test_main_success(tmp_path, monkeypatch, capsys):
    """Test successful CLI execution."""

    csv_file = tmp_path / "sample.csv"
    csv_file.write_text("name,age\nAlex,20\n", encoding="utf-8")

    html_file = tmp_path / "report.html"
    json_file = tmp_path / "results.json"

    results = {
        "total_rows": 1,
        "total_columns": 2,
        "total_issues": 0,
        "quality_status": "PASS",
    }

    monkeypatch.setattr(
        "sys.argv",
        [
            "dataguard",
            str(csv_file),
            "--output",
            str(html_file),
            "--json",
            str(json_file),
        ],
    )

    monkeypatch.setattr(
        cli,
        "analyze_csv",
        lambda path: results,
    )

    monkeypatch.setattr(
        cli,
        "generate_html_report",
        lambda results, output: str(html_file),
    )

    cli.main()

    captured = capsys.readouterr()

    assert "Analysis completed!" in captured.out
    assert "Rows: 1" in captured.out
    assert "Columns: 2" in captured.out
    assert "Detected issues: 0" in captured.out
    assert "Quality status: PASS" in captured.out

    assert json_file.exists()

    saved_results = json.loads(
        json_file.read_text(encoding="utf-8")
    )

    assert saved_results == results


def test_main_analysis_error(monkeypatch, capsys):
    """Test handling of analysis errors."""

    monkeypatch.setattr(
        "sys.argv",
        ["dataguard", "missing.csv"],
    )

    def raise_error(path):
        raise ValueError("Invalid CSV file")

    monkeypatch.setattr(cli, "analyze_csv", raise_error)

    with pytest.raises(SystemExit) as exc_info:
        cli.main()

    assert exc_info.value.code == 1

    captured = capsys.readouterr()

    assert "ERROR: Invalid CSV file" in captured.err


def test_main_report_error(monkeypatch, capsys):
    """Test handling of report generation errors."""

    monkeypatch.setattr(
        "sys.argv",
        ["dataguard", "sample.csv"],
    )

    monkeypatch.setattr(
        cli,
        "analyze_csv",
        lambda path: {
            "total_rows": 1,
            "total_columns": 2,
            "total_issues": 0,
            "quality_status": "PASS",
        },
    )

    def raise_error(results, output):
        raise OSError("Cannot create report")

    monkeypatch.setattr(
        cli,
        "generate_html_report",
        raise_error,
    )

    with pytest.raises(SystemExit) as exc_info:
        cli.main()

    assert exc_info.value.code == 1

    captured = capsys.readouterr()

    assert "ERROR: Cannot create report" in captured.err


def test_main_missing_argument(monkeypatch):
    """Test CLI argument validation."""

    monkeypatch.setattr("sys.argv", ["dataguard"])

    with pytest.raises(SystemExit) as exc_info:
        cli.main()

    assert exc_info.value.code == 2
