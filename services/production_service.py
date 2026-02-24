from datetime import datetime
from storage.json_store import JsonStore

_production = JsonStore("production_records")


def record_output(line_id, order_id, date, hour_data):
    """hour_data: list of ints, output per hour (typically 8 entries)"""
    record = {
        "line_id": line_id,
        "order_id": order_id,
        "date": date,
        "hourly_output": hour_data,
        "total_output": sum(hour_data),
        "recorded_at": datetime.now().isoformat()
    }
    return _production.save(record)


def get_daily_output(line_id, date):
    records = _production.find(line_id=line_id, date=date)
    if records:
        return records[0]
    return None


def get_order_progress(order_id):
    records = _production.find(order_id=order_id)
    total_produced = sum(r.get("total_output", 0) for r in records)
    days_worked = len(records)
    return {
        "order_id": order_id,
        "total_produced": total_produced,
        "days_worked": days_worked,
        "avg_daily": round(total_produced / days_worked, 1) if days_worked > 0 else 0,
        "records": records
    }


def get_line_history(line_id, limit=30):
    records = _production.find(line_id=line_id)
    records.sort(key=lambda r: r.get("date", ""), reverse=True)
    return records[:limit]


def calc_wip(order_id, total_order_qty):
    progress = get_order_progress(order_id)
    produced = progress["total_produced"]
    return {
        "order_qty": total_order_qty,
        "produced": produced,
        "remaining": total_order_qty - produced,
        "completion_pct": round((produced / total_order_qty) * 100, 1) if total_order_qty > 0 else 0
    }
