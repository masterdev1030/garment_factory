from storage.json_store import JsonStore

_production = JsonStore("production_records")


def calc_line_efficiency(line_id, date, smv, working_hours=8, num_operators=1):
    record = None
    for r in _production.find(line_id=line_id):
        if r.get("date") == date:
            record = r
            break

    if not record:
        return None

    produced = record.get("total_output", 0)
    earned_mins = produced * smv
    available_mins = working_hours * 60 * num_operators
    efficiency = (earned_mins / available_mins * 100) if available_mins > 0 else 0

    return {
        "line_id": line_id,
        "date": date,
        "produced": produced,
        "earned_minutes": round(earned_mins, 1),
        "available_minutes": available_mins,
        "efficiency_pct": round(efficiency, 1),
    }


def weekly_efficiency(line_id, dates, smv, working_hours=8, num_operators=1):
    daily = []
    for d in dates:
        eff = calc_line_efficiency(line_id, d, smv, working_hours, num_operators)
        if eff:
            daily.append(eff)

    if not daily:
        return {"avg_efficiency": 0, "days": []}

    avg = sum(d["efficiency_pct"] for d in daily) / len(daily)
    return {
        "avg_efficiency": round(avg, 1),
        "best_day": max(daily, key=lambda x: x["efficiency_pct"]),
        "worst_day": min(daily, key=lambda x: x["efficiency_pct"]),
        "days": daily,
    }


def efficiency_trend(line_id, smv, limit=30):
    records = _production.find(line_id=line_id)
    records.sort(key=lambda r: r.get("date", ""))
    records = records[-limit:]

    trend = []
    for r in records:
        produced = r.get("total_output", 0)
        earned = produced * smv
        eff = (earned / 480 * 100) if 480 > 0 else 0
        trend.append({
            "date": r.get("date"),
            "efficiency": round(eff, 1),
            "output": produced
        })
    return trend
