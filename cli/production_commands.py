import click
from services import production_service


@click.group()
def production():
    """Production tracking"""
    pass


@production.command("record")
@click.option("--line", required=True, help="Line ID")
@click.option("--order", "order_id", required=True)
@click.option("--date", required=True, help="YYYY-MM-DD")
@click.option("--output", required=True, help="Comma-separated hourly output")
def record_output(line, order_id, date, output):
    """Record daily production output"""
    try:
        hourly = [int(x.strip()) for x in output.split(",")]
    except ValueError:
        click.echo("Output must be comma-separated integers", err=True)
        return

    rid = production_service.record_output(line, order_id, date, hourly)
    click.echo(f"Recorded: {rid} (total: {sum(hourly)} pcs)")


@production.command("progress")
@click.argument("order_id")
def show_progress(order_id):
    """Show order production progress"""
    progress = production_service.get_order_progress(order_id)
    click.echo(f"Order: {progress['order_id']}")
    click.echo(f"Total Produced: {progress['total_produced']:,} pcs")
    click.echo(f"Days Worked: {progress['days_worked']}")
    click.echo(f"Avg Daily: {progress['avg_daily']:.0f} pcs")


@production.command("wip")
@click.argument("order_id")
@click.option("--qty", required=True, type=int, help="Total order qty")
def show_wip(order_id, qty):
    """Show work-in-progress status"""
    wip = production_service.calc_wip(order_id, qty)
    click.echo(f"Order Qty: {wip['order_qty']:,}")
    click.echo(f"Produced: {wip['produced']:,}")
    click.echo(f"Remaining: {wip['remaining']:,}")
    click.echo(f"Completion: {wip['completion_pct']:.1f}%")
