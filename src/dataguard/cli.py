
"""Command-line interface for DataGuard."""

import argparse
import json
import sys
from pathlib import Path

from dataguard.analyzer import analyze_csv
from dataguard.report import generate_html_report


def main() -> None:
    """Run DataGuard from the command line."""

    parser = argparse.ArgumentParser(
        description="DataGuard - CSV Data Quality Analyzer"
    )

    parser.add_argument(
        "input",
        help="Path to the CSV file",
    )

    parser.add_argument(
        "--output",
        default="reports/report.html",
        help="Path for the generated HTML report",
    )

    parser.add_argument(
        "--json",
        default="reports/analysis-results.json",
        help="Path for the JSON results",
    )

    args = parser.parse_args()

    try:
        print(f"Analyzing: {args.input}")

        results = analyze_csv(args.input)

        report_path = generate_html_report(
            results,
            args.output,
        )

        json_path = Path(args.json)
        json_path.parent.mkdir(parents=True, exist_ok=True)

        json_path.write_text(
            json.dumps(results, indent=4, ensure_ascii=False),
            encoding="utf-8",
        )

        print("\nAnalysis completed!")
        print(f"Rows: {results['total_rows']}")
        print(f"Columns: {results['total_columns']}")
        print(f"Detected issues: {results['total_issues']}")
        print(f"Quality status: {results['quality_status']}")
        print(f"HTML report: {report_path}")
        print(f"JSON results: {json_path}")

    except (OSError, ValueError, UnicodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
