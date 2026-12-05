
"""Tests for DataGuard HTML report generation."""

from dataguard.analyzer import analyze_csv
from dataguard.report import generate_html_report


def test_generate_html_report(tmp_path):
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text(
        "name,age,email\n"
        "Alex,20,alex@mail.com\n"
        "John,200,invalid-email\n",
        encoding="utf-8",
    )

    analysis = analyze_csv(csv_file)

    output_file = tmp_path / "reports" / "report.html"

    result = generate_html_report(analysis, output_file)

    assert result.exists()
    assert result == output_file

    content = result.read_text(encoding="utf-8")

    assert "DataGuard Quality Report" in content
    assert "Analysis summary" in content
    assert "invalid-email" in content
    assert "Total issues" in content


def test_report_escapes_html_content(tmp_path):
    csv_file = tmp_path / "unsafe.csv"
    csv_file.write_text(
        "name,age,email\n"
        "Alex,20,<script>alert(1)</script>\n",
        encoding="utf-8",
    )

    analysis = analyze_csv(csv_file)

    output_file = tmp_path / "report.html"

    generate_html_report(analysis, output_file)

    content = output_file.read_text(encoding="utf-8")

    assert "<script>" not in content
    assert "&lt;script&gt;" in content
