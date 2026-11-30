"""Checks what the wheel of linkml-phenopackets installs, see `make check-wheel`.

This is run by the Python of an environment that has the wheel, without the
`tools` extra, and the official GA4GH package, which is named `phenopackets`.
It is given a phenopacket in JSON to load.

It does not use the source of the repository: when this file is run as a
script, the path has its own directory, and not the directory it is run from.
"""
import importlib.metadata
import json
import subprocess
import sys
from pathlib import Path

DISTRIBUTION = "linkml-phenopackets"
PACKAGE = "linkml_phenopackets"


def check_files(dist: importlib.metadata.Distribution):
    """The wheel installs the package and nothing else, so that it cannot
    overwrite a file of the official package."""
    # a file that starts with `..` is a command, which is installed outside site-packages
    top_level = {f.parts[0] for f in dist.files if f.parts[0] != ".."}
    metadata = {name for name in top_level if name.endswith(".dist-info")}
    assert top_level - metadata == {PACKAGE}, top_level
    licenses = {f.name for f in dist.files if "licenses" in f.parts}
    assert licenses == {"LICENSE", "NOTICE"}, licenses


def check_version(dist: importlib.metadata.Distribution):
    """The version is the one of the tag, and not the placeholder of pyproject.toml."""
    import linkml_phenopackets

    assert dist.version != "0.0.0", "the package was built without poetry-dynamic-versioning"
    assert linkml_phenopackets.__version__ == dist.version, linkml_phenopackets.__version__


def check_schema():
    """The schema is installed with all the modules that it imports, and so is the JSON Schema."""
    from linkml_runtime import SchemaView

    from linkml_phenopackets.datamodel import JSON_SCHEMA_PATH, MAIN_SCHEMA_PATH

    classes = SchemaView(str(MAIN_SCHEMA_PATH)).all_classes()
    assert "Phenopacket" in classes and "OntologyClass" in classes, len(classes)
    json_schema = json.loads(JSON_SCHEMA_PATH.read_text())
    assert "Phenopacket" in json_schema["$defs"]


def check_classes(example: Path):
    """The dataclasses and the Pydantic models can be used with what the wheel depends on."""
    from linkml_runtime.dumpers import json_dumper
    from linkml_runtime.loaders import json_loader

    from linkml_phenopackets.datamodel.phenopackets import Phenopacket
    from linkml_phenopackets.pydantic import model

    packet = json_loader.load(str(example), Phenopacket)
    assert packet.id == json.loads(example.read_text())["id"]
    assert json.loads(json_dumper.dumps(packet))["id"] == packet.id

    fever = model.OntologyClass(id="HP:0001945", label="Fever")
    packet = model.Phenopacket(
        id="example",
        phenotypicFeatures=[model.PhenotypicFeature(type=fever)],
        metaData=model.MetaData(created="2021-01-01"),
    )
    assert json.loads(packet.model_dump_json())["phenotypicFeatures"][0]["type"]["id"] == fever.id


def check_official_package():
    """The official package is not changed by the installation of this one."""
    from phenopackets.schema.v2.phenopackets_pb2 import Phenopacket

    official = importlib.metadata.distribution("phenopackets")
    assert not any(f.parts[0] == PACKAGE for f in official.files)
    assert Phenopacket(id="example").id == "example"


def check_p3():
    """Without the `tools` extra, p3 says how to install what it needs."""
    p3 = Path(sys.executable).parent / "p3"
    result = subprocess.run([str(p3), "--help"], capture_output=True, text=True)
    assert result.returncode != 0, result.stdout
    assert "linkml-phenopackets[tools]" in result.stderr, result.stderr


def main(example: str):
    dist = importlib.metadata.distribution(DISTRIBUTION)
    check_files(dist)
    check_version(dist)
    check_schema()
    check_classes(Path(example))
    check_official_package()
    check_p3()
    print(f"{DISTRIBUTION} {dist.version}: the wheel is all right")


if __name__ == "__main__":
    main(sys.argv[1])
