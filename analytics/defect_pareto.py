from storage.json_store import JsonStore
from quality.defect_classifier import get_defect_description

_inspections = JsonStore("inspections")


def pareto_analysis(order_id=None):
    if order_id:
        inspections = _inspections.find(order_id=order_id)
    else:
        inspections = _inspections.list_all()

    defect_counts = {}
    for insp in inspections:
        for d in insp.get("defects_found", []):
            code = d["code"]
            qty = d.get("qty", 1)
            defect_counts[code] = defect_counts.get(code, 0) + qty

    if not defect_counts:
        return []

    sorted_defects = sorted(defect_counts.items(), key=lambda x: x[1], reverse=True)
    total = sum(v for _, v in sorted_defects)

    cumulative = 0
    result = []
    for code, count in sorted_defects:
        cumulative += count
        result.append({
            "code": code,
            "description": get_defect_description(code),
            "count": count,
            "pct": round(count / total * 100, 1),
            "cumulative_pct": round(cumulative / total * 100, 1),
        })

    return result


def top_defects(order_id=None, n=5):
    analysis = pareto_analysis(order_id)
    return analysis[:n]
