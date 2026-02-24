from models import Shipment, Carton
from storage.json_store import JsonStore

_shipments = JsonStore("shipments")

DEFAULT_PCS_PER_CARTON = 12


def create_shipment(order_id, ship_date, destination_port=""):
    shipment = Shipment(
        order_id=order_id,
        ship_date=ship_date,
        destination_port=destination_port
    )
    return _shipments.save(shipment.to_dict())


def generate_packing(order, pcs_per_carton=DEFAULT_PCS_PER_CARTON, avg_weight_kg=0.3):
    """Solid pack: each carton has one color, assorted sizes."""
    cartons = []
    carton_no = 1

    for color_brk in order.colors:
        remaining = {s.size: s.qty for s in color_brk.sizes}

        while sum(remaining.values()) > 0:
            carton_sizes = {}
            packed = 0
            for size in list(remaining.keys()):
                can_pack = min(remaining[size], pcs_per_carton - packed)
                if can_pack > 0:
                    carton_sizes[size] = can_pack
                    remaining[size] -= can_pack
                    packed += can_pack
                if packed >= pcs_per_carton:
                    break

            if packed > 0:
                net_wt = round(packed * avg_weight_kg, 2)
                carton = Carton(
                    carton_no=carton_no,
                    size_qty_map=carton_sizes,
                    net_weight_kg=net_wt,
                    gross_weight_kg=round(net_wt + 0.8, 2),
                    dimensions_cm="60x40x30"
                )
                cartons.append(carton)
                carton_no += 1

    return cartons


def get_shipment(shipment_id):
    data = _shipments.get(shipment_id)
    if data:
        return Shipment.from_dict(data)
    return None


def list_shipments(order_id=None):
    if order_id:
        return [Shipment.from_dict(d) for d in _shipments.find(order_id=order_id)]
    return [Shipment.from_dict(d) for d in _shipments.list_all()]


def update_shipment_status(shipment_id, status, **extra):
    updates = {"status": status}
    updates.update(extra)
    return _shipments.update(shipment_id, updates)
