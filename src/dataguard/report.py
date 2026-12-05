
"""HTML report generator for DataGuard."""

import html
from pathlib import Path
from typing import Any


def generate_html_report(
    analysis: dict[str, Any],
    output_path: str | Path,
) -> Path:
    """Generate an HTML report from CSV analysis results."""

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    status = analysis["quality_status"]
    status_class = "success" if status == "PASS" else "warning"

    missing_rows = "".join(
        f"<tr><td>{html.escape(column)}</td>"
        f"<td>{count}</td></tr>"
        for column, count in analysis["missing_values"].items()
    )

    email_rows = "".join(
        "<tr>"
        f"<td>{item['row']}</td>"
        f"<td>{html.escape(item['value'])}</td>"
        "</tr>"
        for item in analysis["invalid_emails"]
    )

    age_rows = "".join(
        "<tr>"
        f"<td>{item['row']}</td>"
        f"<td>{html.escape(str(item['value']))}</td>"
        f"<td>{html.escape(', '.join(item['errors']))}</td>"
        "</tr>"
        for item in analysis["age_issues"]
    )

    if not email_rows:
        email_rows = '<tr><td colspan="2">No invalid emails found</td></tr>'

    if not age_rows:
        age_rows = '<tr><td colspan="3">No age issues found</td></tr>'

    if not missing_rows:
        missing_rows = '<tr><td colspan="2">No columns found</td></tr>'

    file_name = html.escape(analysis["file_name"])
    columns = ", ".join(
        html.escape(column) for column in analysis["columns"]
    )

    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DataGuard Quality Report</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #f3f4f6;
    color: #1f2937;
    margin: 0;
    padding: 30px;
}}
.container {{
    max-width: 1000px;
    margin: auto;
}}
h1 {{ color: #2563eb; }}
.card {{
    background: white;
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 20px;
    box-shadow: 0 2px 8px #0000000d;
}}
.stats {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 15px;
}}
.stat {{
    background: #eff6ff;
    padding: 18px;
    border-radius: 10px;
}}
.stat strong {{
    display: block;
    font-size: 28px;
    color: #2563eb;
}}
.success {{ color: #15803d; }}
.warning {{ color: #b45309; }}
table {{
    width: 100%;
    border-collapse: collapse;
}}
th, td {{
    padding: 12px;
    border-bottom: 1px solid #e5e7eb;
    text-align: left;
}}
th {{ background: #eff6ff; }}
footer {{
    color: #6b7280;
    margin-top: 30px;
    text-align: center;
}}
</style>
</head>
<body>
<div class="container">
<h1>DataGuard Quality Report</h1>

<div class="card">
    <h2>Analysis summary</h2>
    <p>File: <strong>{file_name}</strong></p>
    <p>Status:
        <strong class="{status_class}">{html.escape(status)}</strong>
    </p>
    <p>Columns: {columns}</p>
</div>

<div class="stats">
    <div class="stat">
        <strong>{analysis["total_rows"]}</strong>
        Total rows
    </div>
    <div class="stat">
        <strong>{analysis["total_columns"]}</strong>
        Total columns
    </div>
    <div class="stat">
        <strong>{analysis["missing_total"]}</strong>
        Missing values
    </div>
    <div class="stat">
        <strong>{analysis["duplicate_rows"]}</strong>
        Duplicate rows
    </div>
    <div class="stat">
        <strong>{analysis["total_issues"]}</strong>
        Total issues
    </div>
</div>

<div class="card">
    <h2>Missing values by column</h2>
    <table>
        <tr><th>Column</th><th>Missing values</th></tr>
        {missing_rows}
    </table>
</div>

<div class="card">
    <h2>Invalid email addresses</h2>
    <table>
        <tr><th>CSV row</th><th>Email</th></tr>
        {email_rows}
    </table>
</div>

<div class="card">
    <h2>Age validation issues</h2>
    <table>
        <tr><th>CSV row</th><th>Value</th><th>Errors</th></tr>
        {age_rows}
    </table>
</div>

<footer>
    Generated automatically by DataGuard
</footer>
</div>
</body>
</html>
"""

    output.write_text(document, encoding="utf-8")
    return output
