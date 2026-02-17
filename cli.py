import click
from pathlib import Path


@click.group()
def main():
    """QC Engine CLI"""
    pass


@main.command()
@click.argument("dataset_path", type=click.Path(exists=True))
def summary(dataset_path):
    """Print dataset summary."""
    path = Path(dataset_path)

    files = list(path.rglob("*"))
    n_files = len([f for f in files if f.is_file()])
    n_dirs = len([f for f in files if f.is_dir()])

    click.echo("Dataset Summary")
    click.echo("----------------")
    click.echo(f"Path: {path}")
    click.echo(f"Files: {n_files}")
    click.echo(f"Directories: {n_dirs}")


if __name__ == "__main__":
    main()
