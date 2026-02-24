import click
from services import quality_service
from reports import inspection_report


@click.group()
def quality():
    """Quality control"""
    pass


@quality.command("inspect")
@click.option("--order", "order_id", required=True)
@click.option("--lot-size", required=True, type=int)
@click.option("--aql", default="2.5")
def start_inspection(order_id, lot_size, aql):
    """Start a new AQL inspection"""
    insp_id = quality_service.run_inspection(order_id, lot_size, aql)
    insp = quality_service.get_inspection(insp_id)
    click.echo(f"Inspection started: {insp_id}")
    click.echo(f"Sample size: {insp['sample_size']}")
    click.echo(f"Accept/Reject: {insp['accept_num']}/{insp['reject_num']}")


@quality.command("defect")
@click.option("--inspection", "insp_id", required=True)
@click.option("--code", required=True)
@click.option("--location", default="")
@click.option("--qty", default=1, type=int)
def record_defect(insp_id, code, location, qty):
    """Record a defect during inspection"""
    try:
        defect = quality_service.record_defect(insp_id, code, location, qty)
        click.echo(f"Recorded: {defect['code']} ({defect['category']}) x{qty}")
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)


@quality.command("finalize")
@click.argument("inspection_id")
def finalize(inspection_id):
    """Finalize inspection and get result"""
    try:
        result = quality_service.finalize_inspection(inspection_id)
        status = "PASS" if result == "pass" else "FAIL"
        click.echo(f"Result: {status}")
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)


@quality.command("report")
@click.argument("inspection_id")
def show_report(inspection_id):
    """Show inspection report"""
    report = inspection_report.generate(inspection_id)
    click.echo(report)
