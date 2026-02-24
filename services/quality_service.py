from datetime import datetime
from quality.aql_inspector import determine_sample_size, evaluate_inspection
from quality.defect_classifier import classify_defect
from storage.json_store import JsonStore

_inspections = JsonStore("inspections")


def run_inspection(order_id, lot_size, aql_level="2.5", inspection_level="II"):
    sample_size, accept_num, reject_num = determine_sample_size(
        lot_size, aql_level, inspection_level
    )
    inspection = {
        "order_id": order_id,
        "lot_size": lot_size,
        "sample_size": sample_size,
        "aql_level": aql_level,
        "accept_num": accept_num,
        "reject_num": reject_num,
        "defects_found": [],
        "status": "in_progress",
        "started_at": datetime.now().isoformat()
    }
    return _inspections.save(inspection)


def record_defect(inspection_id, defect_code, location="", qty=1):
    insp = _inspections.get(inspection_id)
    if not insp:
        raise ValueError(f"Inspection {inspection_id} not found")

    category = classify_defect(defect_code)
    defect = {
        "code": defect_code,
        "category": category,
        "location": location,
        "qty": qty,
        "recorded_at": datetime.now().isoformat()
    }
    insp.setdefault("defects_found", []).append(defect)
    _inspections.update(inspection_id, insp)
    return defect


def finalize_inspection(inspection_id):
    insp = _inspections.get(inspection_id)
    if not insp:
        raise ValueError(f"Inspection {inspection_id} not found")

    defects = insp.get("defects_found", [])
    result = evaluate_inspection(
        total_defects=sum(d["qty"] for d in defects if d["category"] != "critical"),
        critical_defects=sum(d["qty"] for d in defects if d["category"] == "critical"),
        accept_num=insp["accept_num"]
    )

    insp["status"] = result
    insp["completed_at"] = datetime.now().isoformat()
    _inspections.update(inspection_id, insp)
    return result


def get_inspection(inspection_id):
    return _inspections.get(inspection_id)


def list_inspections(order_id=None):
    if order_id:
        return _inspections.find(order_id=order_id)
    return _inspections.list_all()
