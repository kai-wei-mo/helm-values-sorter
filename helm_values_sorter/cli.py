import sys
from datetime import datetime
from pathlib import Path

import click

from .exceptions import HelmValuesSorterError
from .sorter import sort_values
from .yaml_loader import dump_yaml, load_yaml, serialize_yaml


@click.command()
@click.option(
    "--default",
    "default_path",
    default="default.yaml",
    show_default=True,
    type=click.Path(path_type=Path),
    help="Path to default.yaml",
)
@click.option(
    "--values",
    "values_path",
    default="values.yaml",
    show_default=True,
    type=click.Path(path_type=Path),
    help="Path to values.yaml",
)
def main(default_path: Path, values_path: Path):
    """
    Sort Helm values.yaml according to default.yaml key ordering.
    """

    try:
        if not default_path.exists():
            raise HelmValuesSorterError(f"{default_path} does not exist")

        if not values_path.exists():
            raise HelmValuesSorterError(f"{values_path} does not exist")

        default = load_yaml(default_path)
        values = load_yaml(values_path)
        result = sort_values(default, values)

        if serialize_yaml(values) == serialize_yaml(result):
            click.echo("No changes needed.")
            return

        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        output_path = values_path.with_name(
            f"{values_path.stem}-{timestamp}.yaml"
        )

        dump_yaml(result, output_path)

        click.echo(f"Wrote sorted file to {output_path}")

    except HelmValuesSorterError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
