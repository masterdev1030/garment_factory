from services.bom_service import get_bom, calc_total_requirement
from storage.json_store import JsonStore
from utils.calculations import calc_cmt_cost, calc_fob_price

_materials = JsonStore("materials")


def get_material_cost(material_id):
    mat = _materials.get(material_id)
    if not mat:
        return 0
    if "price_per_yard" in mat:
        return mat["price_per_yard"]
    return mat.get("price_per_unit", 0)


def calc_garment_cost(bom_id, order_qty, total_smv):
    requirements = calc_total_requirement(bom_id, order_qty)

    fabric_cost = 0
    trim_cost = 0
    for mat_id, req in requirements.items():
        unit_cost = get_material_cost(mat_id)
        per_pc_cost = req["effective_per_pc"] * unit_cost
        if req["material_type"] == "fabric":
            fabric_cost += per_pc_cost
        else:
            trim_cost += per_pc_cost

    cmt = calc_cmt_cost(total_smv)
    fob = calc_fob_price(fabric_cost, trim_cost, cmt)

    return {
        "fabric_cost_per_pc": round(fabric_cost, 4),
        "trim_cost_per_pc": round(trim_cost, 4),
        "cmt_per_pc": cmt,
        "fob_per_pc": fob,
        "total_fabric": round(fabric_cost * order_qty, 2),
        "total_trim": round(trim_cost * order_qty, 2),
        "total_cmt": round(cmt * order_qty, 2),
        "total_fob": round(fob * order_qty, 2),
    }


def quick_cmt_estimate(total_smv):
    return calc_cmt_cost(total_smv)


def compare_costing(style_smv_list):
    results = []
    for name, smv in style_smv_list:
        cmt = calc_cmt_cost(smv)
        results.append({"style": name, "smv": smv, "cmt": cmt})
    return results
