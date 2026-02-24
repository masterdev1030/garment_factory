from datetime import datetime
from storage.json_store import JsonStore

_orders = JsonStore("orders")
_shipments = JsonStore("shipments")


def calc_otd_rate(buyer_id=None):
    orders = _orders.list_all()
    if buyer_id:
        orders = [o for o in orders if o.get("buyer_id") == buyer_id]

    if not orders:
        return {"rate": 0, "total": 0, "on_time": 0, "late": 0}

    on_time = 0
    late = 0
    no_ship = 0

    for order in orders:
        ship_date = order.get("ship_date")
        if not ship_date:
            continue

        shipments = _shipments.find(order_id=order["id"])
        if not shipments:
            no_ship += 1
            continue

        actual_ship = shipments[0].get("ship_date", "")
        if actual_ship and actual_ship <= ship_date:
            on_time += 1
        else:
            late += 1

    total = on_time + late
    rate = (on_time / total * 100) if total > 0 else 0
    return {
        "rate": round(rate, 1),
        "total": total,
        "on_time": on_time,
        "late": late,
        "not_shipped": no_ship,
    }


def delivery_delays(buyer_id=None):
    orders = _orders.list_all()
    if buyer_id:
        orders = [o for o in orders if o.get("buyer_id") == buyer_id]

    delays = []
    for order in orders:
        target = order.get("ship_date", "")
        if not target:
            continue

        shipments = _shipments.find(order_id=order["id"])
        if not shipments:
            continue

        actual = shipments[0].get("ship_date", "")
        if actual > target:
            try:
                t = datetime.fromisoformat(target)
                a = datetime.fromisoformat(actual)
                days_late = (a - t).days
            except ValueError:
                days_late = 0

            delays.append({
                "po_number": order.get("po_number"),
                "target": target,
                "actual": actual,
                "days_late": days_late,
            })

    delays.sort(key=lambda x: x["days_late"], reverse=True)
    return delays
