from utils.formatters import format_table


def generate(shipment_data, order_data=None):
    header = f"SHIPMENT REPORT - {shipment_data.get('id', 'N/A')}"
    sep = "=" * len(header)

    info = [
        f"Order: {shipment_data.get('order_id', 'N/A')}",
        f"Ship Date: {shipment_data.get('ship_date', 'N/A')}",
        f"Destination: {shipment_data.get('destination_port', 'N/A')}",
        f"Vessel: {shipment_data.get('vessel_name', 'N/A')}",
        f"Container: {shipment_data.get('container_number', 'N/A')}",
        f"Status: {shipment_data.get('status', 'N/A')}",
    ]

    cartons = shipment_data.get("cartons", [])
    carton_rows = []
    total_pcs = 0
    total_gross = 0

    for c in cartons:
        pcs = sum(c.get("size_qty_map", {}).values())
        total_pcs += pcs
        gross = c.get("gross_weight_kg", 0)
        total_gross += gross
        sizes_str = ", ".join(f"{s}:{q}" for s, q in c.get("size_qty_map", {}).items())
        carton_rows.append([
            c.get("carton_no", ""),
            sizes_str,
            pcs,
            f"{c.get('net_weight_kg', 0):.2f}",
            f"{gross:.2f}",
            c.get("dimensions_cm", ""),
        ])

    carton_table = format_table(
        carton_rows,
        headers=["Ctn#", "Size Breakdown", "Pcs", "Net Wt(kg)", "Gross Wt(kg)", "Dims(cm)"]
    ) if carton_rows else "No cartons"

    summary = [
        f"Total Cartons: {len(cartons)}",
        f"Total Pieces: {total_pcs:,}",
        f"Total Gross Weight: {total_gross:.2f} kg",
    ]

    parts = [
        header, sep, "",
        "\n".join(info), "",
        "PACKING LIST:", carton_table, "",
        "SUMMARY:", "\n".join(summary)
    ]
    return "\n".join(parts)
