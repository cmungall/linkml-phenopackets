from pathlib import Path

THIS_PATH = Path(__file__).parent

SCHEMA_DIRECTORY = THIS_PATH.parent / "schema"
MAIN_SCHEMA_PATH = SCHEMA_DIRECTORY / "phenopackets.yaml"

# the JSON Schema that is generated from the schema, see `make jsonschema`
JSON_SCHEMA_PATH = THIS_PATH.parent / "jsonschema" / "phenopackets.schema.json"
