import click
from services import order_service
from utils.formatters import format_table, format_size_matrix


@click.group()
def order():
    """Manage orders and buyers"""
    pass


@order.command("add-buyer")
@click.option("--name", required=True)
@click.option("--code", required=True)
@click.option("--country", required=True)
@click.option("--contact", default="")
@click.option("--email", default="")
def add_buyer(name, code, country, contact, email):
    """Register a new buyer"""
    try:
        buyer_id = order_service.add_buyer(
            name=name, code=code, country=country,
            contact_person=contact, email=email
        )
        click.echo(f"Buyer created: {buyer_id}")
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)


@order.command("list-buyers")
def list_buyers():
    """List all buyers"""
    buyers = order_service.list_buyers()
    if not buyers:
        click.echo("No buyers found")
        return

    rows = [[b.code, b.name, b.country, b.email] for b in buyers]
    click.echo(format_table(rows, headers=["Code", "Name", "Country", "Email"]))


@order.command("create")
@click.option("--po", required=True, help="PO number")
@click.option("--buyer", required=True, help="Buyer ID or code")
@click.option("--style", required=True, help="Style ID")
@click.option("--ship-date", default="")
def create_order(po, buyer, style, ship_date):
    """Create a new order"""
    try:
        oid = order_service.create_order(
            po_number=po, buyer_id=buyer,
            style_id=style, ship_date=ship_date
        )
        click.echo(f"Order created: {oid}")
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)


@order.command("list")
@click.option("--status", default=None)
def list_orders(status):
    """List orders"""
    orders = order_service.list_orders(status=status)
    if not orders:
        click.echo("No orders found")
        return

    rows = [
        [o.po_number, o.buyer_id, o.style_id, o.total_qty, o.status, o.ship_date]
        for o in orders
    ]
    click.echo(format_table(
        rows, headers=["PO", "Buyer", "Style", "Qty", "Status", "Ship Date"]
    ))


@order.command("show")
@click.argument("order_id")
def show_order(order_id):
    """Show order details"""
    o = order_service.get_order(order_id)
    if not o:
        click.echo(f"Order {order_id} not found")
        return

    click.echo(f"PO: {o.po_number}")
    click.echo(f"Buyer: {o.buyer_id}")
    click.echo(f"Style: {o.style_id}")
    click.echo(f"Status: {o.status}")
    click.echo(f"Ship Date: {o.ship_date}")
    click.echo(f"Total Qty: {o.total_qty}")

    if o.colors:
        click.echo("\nSize/Color Matrix:")
        colors_data = [
            {"color": c.color, "sizes": [{"size": s.size, "qty": s.qty} for s in c.sizes]}
            for c in o.colors
        ]
        click.echo(format_size_matrix(colors_data))
