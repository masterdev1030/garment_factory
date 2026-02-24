from models import Order, Buyer
from storage.json_store import JsonStore

_orders = JsonStore("orders")
_buyers = JsonStore("buyers")


def add_buyer(name, code, country, **kwargs):
    existing = _buyers.find(code=code)
    if existing:
        raise ValueError(f"Buyer with code '{code}' already exists")
    buyer = Buyer(name=name, code=code, country=country, **kwargs)
    return _buyers.save(buyer.to_dict())


def get_buyer(buyer_id):
    data = _buyers.get(buyer_id)
    if data:
        return Buyer.from_dict(data)
    return None


def find_buyer_by_code(code):
    results = _buyers.find(code=code)
    if results:
        return Buyer.from_dict(results[0])
    return None


def list_buyers():
    return [Buyer.from_dict(d) for d in _buyers.list_all()]


def create_order(po_number, buyer_id, style_id, colors=None, **kwargs):
    existing = _orders.find(po_number=po_number)
    if existing:
        raise ValueError(f"Order {po_number} already exists")

    order = Order(
        po_number=po_number,
        buyer_id=buyer_id,
        style_id=style_id,
        colors=colors or [],
        **kwargs
    )
    return _orders.save(order.to_dict())


def get_order(order_id):
    data = _orders.get(order_id)
    if data:
        return Order.from_dict(data)
    return None


def find_order_by_po(po_number):
    results = _orders.find(po_number=po_number)
    if results:
        return Order.from_dict(results[0])
    return None


def list_orders(status=None):
    orders = _orders.list_all()
    if status:
        orders = [o for o in orders if o.get("status") == status]
    return [Order.from_dict(o) for o in orders]


def update_order_status(order_id, status):
    return _orders.update(order_id, {"status": status})
