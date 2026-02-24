from models import BillOfMaterials, BomLine
from storage.json_store import JsonStore

_boms = JsonStore("boms")


def create_bom(style_id, order_id, lines=None):
    bom = BillOfMaterials(
        style_id=style_id,
        order_id=order_id,
        lines=lines or []
    )
    return _boms.save(bom.to_dict())


def add_line(bom_id, material_id, material_type, consumption, uom, wastage=3.0):
    bom_data = _boms.get(bom_id)
    if not bom_data:
        raise ValueError(f"BOM {bom_id} not found")

    line = BomLine(
        material_id=material_id,
        material_type=material_type,
        consumption_per_pc=consumption,
        uom=uom,
        wastage_pct=wastage
    )
    bom_data.setdefault("lines", []).append(line.__dict__)
    _boms.update(bom_id, bom_data)
    return bom_data


def get_bom(bom_id):
    data = _boms.get(bom_id)
    if data:
        return BillOfMaterials.from_dict(data)
    return None


def get_bom_for_order(order_id):
    results = _boms.find(order_id=order_id)
    if results:
        return BillOfMaterials.from_dict(results[0])
    return None


def calc_total_requirement(bom_id, order_qty):
    bom = get_bom(bom_id)
    if not bom:
        return {}

    requirements = {}
    for line in bom.lines:
        effective = line.effective_consumption
        total = effective * order_qty
        requirements[line.material_id] = {
            "material_type": line.material_type,
            "per_pc": line.consumption_per_pc,
            "wastage_pct": line.wastage_pct,
            "effective_per_pc": effective,
            "total_required": round(total, 2),
            "uom": line.uom
        }
    return requirements
