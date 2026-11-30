"""The ``p3`` command.

Its subcommands are in :mod:`linkml_phenopackets.cli.cli`. They use the packages of
the ``tools`` extra, so that module is imported only when ``p3`` runs.
"""
import sys

# The packages of the `tools` extra that are missing when it is not installed.
# The other ones are installed with linkml-runtime.
TOOLS_MODULES = {"bioregistry", "linkml", "oaklib"}


def main():
    """Run ``p3``, or say how to install what it needs."""
    try:
        from linkml_phenopackets.cli.cli import main as p3
    except ModuleNotFoundError as e:
        if e.name is None or e.name.split(".")[0] not in TOOLS_MODULES:
            raise
        sys.exit(
            f"p3 needs the module '{e.name}', which is not installed.\n"
            "Install what p3 needs with: pip install 'linkml-phenopackets[tools]'"
        )
    p3()
