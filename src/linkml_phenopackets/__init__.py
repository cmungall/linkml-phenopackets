"""A LinkML rendering of the GA4GH Phenopacket Schema.

This is not the official GA4GH library. That one is the ``phenopackets`` package,
which has the classes that are generated from the protobuf files.

- :mod:`linkml_phenopackets.datamodel.phenopackets` has the dataclasses
- :mod:`linkml_phenopackets.pydantic.model` has the Pydantic models
- :mod:`linkml_phenopackets.datamodel` has the paths of the schema and of the JSON Schema
"""
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("linkml-phenopackets")
except PackageNotFoundError:
    # the source is on the path, but the package is not installed
    __version__ = "0.0.0"
