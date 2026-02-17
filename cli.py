import click
from pathlib import Path



@click.group()
def main():
    """QC Engine CLI."""
    print("Hello, QC Engine!")
    pass

@main.command()
@click.argument("input_file", type=click.Path(exists=True))
def summary(input_file):
    """print dataset summary"""


if __name__ == "__main__":
    main()