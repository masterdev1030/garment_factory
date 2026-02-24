from datetime import datetime
from utils.formatters import format_table
from storage.json_store import JsonStore

_production = JsonStore("production_records")


def generate(date=None):
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    records = [r for r in _production.list_all() if r.get("date") == date]

    if not records:
        return f"No production data for {date}"

    lines = []
    total_output = 0
    for r in records:
        hourly = r.get("hourly_output", [])
        output = r.get("total_output", 0)
        total_output += output
        lines.append([
            r.get("line_id", ""),
            r.get("order_id", ""),
            output,
            len(hourly),
            max(hourly) if hourly else 0,
            min(hourly) if hourly else 0,
        ])

    header = f"DAILY PRODUCTION REPORT - {date}"
    sep = "=" * len(header)

    table = format_table(
        lines,
        headers=["Line", "Order", "Total Output", "Hours", "Best Hour", "Worst Hour"]
    )

    return f"{header}\n{sep}\n\n{table}\n\nTotal output across all lines: {total_output} pcs"
