from models import CutPlan, MarkerInfo
from storage.json_store import JsonStore

_cut_plans = JsonStore("cut_plans")


def create_cut_plan(order_id, fabric_id, spreading_method="face-up"):
    plan = CutPlan(
        order_id=order_id,
        fabric_id=fabric_id,
        spreading_method=spreading_method
    )
    return _cut_plans.save(plan.to_dict())


def add_marker(plan_id, marker_id, sizes, length_yards, width_inches, efficiency=0.0):
    plan = _cut_plans.get(plan_id)
    if not plan:
        raise ValueError(f"Cut plan {plan_id} not found")

    marker = MarkerInfo(
        marker_id=marker_id,
        sizes=sizes,
        length_yards=length_yards,
        width_inches=width_inches,
        efficiency_pct=efficiency
    )
    plan.setdefault("markers", []).append(marker.__dict__)
    _cut_plans.update(plan_id, plan)
    return plan


def calc_plies_needed(order_qty_per_size, pcs_per_ply):
    if pcs_per_ply == 0:
        return 0
    return -(-order_qty_per_size // pcs_per_ply)


def get_cut_plan(plan_id):
    data = _cut_plans.get(plan_id)
    if data:
        return CutPlan.from_dict(data)
    return None


def list_cut_plans(order_id=None):
    if order_id:
        return [CutPlan.from_dict(d) for d in _cut_plans.find(order_id=order_id)]
    return [CutPlan.from_dict(d) for d in _cut_plans.list_all()]


def calc_fabric_needed(plan_id, plies):
    plan = get_cut_plan(plan_id)
    if not plan or not plan.markers:
        return 0

    total_yards = 0
    for marker in plan.markers:
        total_yards += marker.length_yards * plies
    return round(total_yards, 2)
