from utils.formatters import format_currency, format_table


def generate(style_info, cost_data, order_qty):
    header = f"COSTING SHEET - {style_info.get('style_number', 'N/A')}"
    sep = "=" * len(header)

    info = [
        f"Style: {style_info.get('style_number', '')} - {style_info.get('description', '')}",
        f"Garment Type: {style_info.get('garment_type', '')}",
        f"Order Qty: {order_qty:,} pcs",
        f"Total SMV: {style_info.get('total_smv', 0):.2f} min",
    ]

    rows = [
        ["Fabric Cost", format_currency(cost_data["fabric_cost_per_pc"]),
         format_currency(cost_data["total_fabric"])],
        ["Trim Cost", format_currency(cost_data["trim_cost_per_pc"]),
         format_currency(cost_data["total_trim"])],
        ["CMT", format_currency(cost_data["cmt_per_pc"]),
         format_currency(cost_data["total_cmt"])],
        ["FOB Price", format_currency(cost_data["fob_per_pc"]),
         format_currency(cost_data["total_fob"])],
    ]

    table = format_table(rows, headers=["Component", "Per Pc", "Total"])

    parts = [header, sep, "", "\n".join(info), "", table]
    return "\n".join(parts)
