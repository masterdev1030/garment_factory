from utils.formatters import format_table


def generate(cut_plan_data, fabric_usage):
    header = f"CUTTING REPORT - Order {cut_plan_data.get('order_id', 'N/A')}"
    sep = "=" * len(header)

    info = [
        f"Fabric: {cut_plan_data.get('fabric_id', 'N/A')}",
        f"Spreading: {cut_plan_data.get('spreading_method', 'N/A')}",
        f"Total Plies: {cut_plan_data.get('total_plies', 0)}",
    ]

    markers = cut_plan_data.get("markers", [])
    marker_rows = []
    for m in markers:
        marker_rows.append([
            m.get("marker_id", ""),
            ", ".join(m.get("sizes", [])),
            f"{m.get('length_yards', 0):.2f}",
            f"{m.get('efficiency_pct', 0):.1f}%",
        ])

    marker_table = format_table(
        marker_rows,
        headers=["Marker", "Sizes", "Length (yds)", "Efficiency"]
    ) if marker_rows else "No markers"

    usage_lines = []
    if fabric_usage:
        usage_lines = [
            f"Fabric Issued: {fabric_usage.get('issued', 0):.2f} yds",
            f"Fabric Used: {fabric_usage.get('used', 0):.2f} yds",
            f"Waste: {fabric_usage.get('waste', 0):.2f} yds ({fabric_usage.get('waste_pct', 0):.1f}%)",
        ]

    parts = [
        header, sep, "",
        "\n".join(info), "",
        "MARKERS:", marker_table, "",
        "FABRIC USAGE:", "\n".join(usage_lines) if usage_lines else "N/A"
    ]
    return "\n".join(parts)
