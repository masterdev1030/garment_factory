import click
from reports import daily_production_report, costing_sheet
from services import costing_service, order_service
from storage.json_store import JsonStore


@click.group()
def report():
    """Generate reports"""
    pass


@report.command("daily")
@click.option("--date", default=None, help="YYYY-MM-DD, defaults to today")
def daily(date):
    """Daily production report"""
    output = daily_production_report.generate(date)
    click.echo(output)


@report.command("costing")
@click.option("--style-id", required=True)
@click.option("--bom-id", required=True)
@click.option("--qty", required=True, type=int)
def costing(style_id, bom_id, qty):
    """Generate costing sheet"""
    styles = JsonStore("styles")
    style_data = styles.get(style_id)
    if not style_data:
        click.echo(f"Style {style_id} not found", err=True)
        return

    from models import Style
    style = Style.from_dict(style_data)
    costs = costing_service.calc_garment_cost(bom_id, qty, style.total_smv)
    output = costing_sheet.generate(style_data, costs, qty)
    click.echo(output)


@report.command("orders")
@click.option("--status", default=None)
def orders_report(status):
    """List all orders summary"""
    orders = order_service.list_orders(status=status)
    if not orders:
        click.echo("No orders")
        return

    from utils.formatters import format_table
    rows = []
    for o in orders:
        rows.append([o.po_number, o.buyer_id, o.total_qty, o.status, o.ship_date])
    click.echo(format_table(rows, headers=["PO", "Buyer", "Qty", "Status", "Ship Date"]))
