from tabulate import tabulate


def format_currency(amount, currency="USD"):
    symbols = {"USD": "$", "EUR": "€", "GBP": "£", "BDT": "৳", "CNY": "¥"}
    sym = symbols.get(currency, currency + " ")
    return f"{sym}{amount:,.2f}"


def format_pct(value):
    return f"{value:.1f}%"


def format_table(data, headers, fmt="simple"):
    return tabulate(data, headers=headers, tablefmt=fmt)


def format_size_matrix(colors_data):
    if not colors_data:
        return "No color/size data"

    all_sizes = []
    for c in colors_data:
        for s in c.get("sizes", []):
            if s["size"] not in all_sizes:
                all_sizes.append(s["size"])

    rows = []
    for c in colors_data:
        row = [c["color"]]
        size_map = {s["size"]: s["qty"] for s in c.get("sizes", [])}
        for sz in all_sizes:
            row.append(size_map.get(sz, 0))
        row.append(sum(size_map.values()))
        rows.append(row)

    headers = ["Color"] + all_sizes + ["Total"]
    return tabulate(rows, headers=headers, tablefmt="simple")


def format_order_summary(order_dict):
    lines = [
        f"PO: {order_dict['po_number']}",
        f"Buyer: {order_dict.get('buyer_id', 'N/A')}",
        f"Style: {order_dict.get('style_id', 'N/A')}",
        f"Status: {order_dict.get('status', 'N/A')}",
        f"Ship Date: {order_dict.get('ship_date', 'N/A')}",
    ]
    return "\n".join(lines)
