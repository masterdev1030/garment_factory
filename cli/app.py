import click


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Garment Factory Production Management System"""
    pass


def _register():
    from cli.order_commands import order
    from cli.production_commands import production
    from cli.quality_commands import quality
    from cli.report_commands import report

    cli.add_command(order)
    cli.add_command(production)
    cli.add_command(quality, name="qc")
    cli.add_command(report)


_register()
