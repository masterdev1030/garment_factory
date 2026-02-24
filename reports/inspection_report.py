from utils.formatters import format_table
from quality.defect_classifier import get_defect_description, summarize_defects
from storage.json_store import JsonStore

_inspections = JsonStore("inspections")


def generate(inspection_id):
    insp = _inspections.get(inspection_id)
    if not insp:
        return f"Inspection {inspection_id} not found"

    defects = insp.get("defects_found", [])
    summary = summarize_defects(defects)

    header = f"INSPECTION REPORT - {inspection_id}"
    sep = "=" * len(header)

    info = [
        f"Order: {insp.get('order_id', 'N/A')}",
        f"Lot Size: {insp.get('lot_size', 'N/A')}",
        f"Sample Size: {insp.get('sample_size', 'N/A')}",
        f"AQL Level: {insp.get('aql_level', 'N/A')}",
        f"Accept/Reject: {insp.get('accept_num', 0)} / {insp.get('reject_num', 0)}",
        f"Result: {insp.get('status', 'N/A').upper()}",
    ]

    defect_rows = []
    for code, count in summary["by_code"].items():
        desc = get_defect_description(code)
        defect_rows.append([code, desc, count])

    defect_table = format_table(
        defect_rows, headers=["Code", "Description", "Count"]
    ) if defect_rows else "No defects found"

    category_lines = [
        f"  Critical: {summary['by_category']['critical']}",
        f"  Major: {summary['by_category']['major']}",
        f"  Minor: {summary['by_category']['minor']}",
        f"  Total: {summary['total']}",
    ]

    parts = [
        header, sep, "",
        "\n".join(info), "",
        "DEFECTS FOUND:", defect_table, "",
        "BY CATEGORY:", "\n".join(category_lines),
    ]

    return "\n".join(parts)
