SRC = src/linkml_phenopackets/schema/phenopackets.yaml
RUN = poetry run
CORE_MODS = timestamp any base measurement medical_action genome phenotypic_feature biosample disease interpretation individual meta_data pedigree vrs vrsatile phenopackets

all:
	$(RUN) gen-project -d project $(SRC)

# The site is built from docs/, which is not in the repository: it holds a copy
# of src/docs and what is generated from the schema. gen-doc makes the pages of
# the classes, slots, enums and types. It takes a template from $(TEMPLATEDIR)
# when there is one for the kind of page, and from linkml itself otherwise.
# gen-erdiagram makes the diagram that src/docs/schema-diagram.md shows.
DOCS = docs
TEMPLATEDIR = src/doc-templates

gendocs:
	mkdir -p $(DOCS)
	cp -r src/docs/* $(DOCS)/
	$(RUN) gen-doc -d $(DOCS)/ --template-directory $(TEMPLATEDIR) --diagram-type er_diagram --truncate-descriptions false $(SRC)
	$(RUN) gen-erdiagram --format mermaid $(SRC) > $(DOCS)/schema-diagram.mmd

py:
	cp project/phenopackets.py src/linkml_phenopackets/datamodel/

# the JSON Schema that the package includes
jsonschema:
	cp project/jsonschema/phenopackets.schema.json src/linkml_phenopackets/jsonschema/


src/linkml_phenopackets/pydantic/model.py: $(SRC)
	$(RUN) gen-pydantic $< > $@

#src/linkml_phenopackets/datamodel/%.py: src/linkml_phenopackets/schema/%.yaml
#	$(RUN) gen-python $< > $@.tmp && mv $@.tmp $@

test:
	$(RUN) python -m unittest

# Builds the package in dist/, and installs the wheel in a new environment without
# the `tools` extra. The tests run with all the extras, so this is what shows that
# the schema is in the wheel, and that the classes need nothing but the core dependencies.
WHEEL_ENV = tmp/wheel-env
check-wheel:
	poetry build --clean
	$(RUN) python -m venv --clear $(WHEEL_ENV)
	$(WHEEL_ENV)/bin/pip install --quiet dist/*.whl
	$(WHEEL_ENV)/bin/python -c "from linkml_runtime import SchemaView; from linkml_phenopackets.datamodel import MAIN_SCHEMA_PATH, JSON_SCHEMA_PATH; from linkml_phenopackets.pydantic import model; assert JSON_SCHEMA_PATH.exists(); SchemaView(str(MAIN_SCHEMA_PATH)).all_classes()"

sync-examples:
	cp tests/output/examples/* examples/

# Show the site on http://127.0.0.1:8000/linkml-phenopackets/
serve: gendocs
	$(RUN) mkdocs serve

gh-deploy:
	$(RUN) mkdocs gh-deploy

# Deploy gh docs
deploy-gh-doc: gendocs
	$(RUN) mkdocs gh-deploy

clean-site:
	rm site/*

sheets/phenopackets.tsv: $(SRC)
	$(RUN) linkml2sheets sheets/phenopackets-spec.tsv -s $< -o $@

nb:
	$(RUN) poetry run jupyter notebook

## --------------------
## TEST/VALIDATIONS
## --------------------

EXAMPLES = \
acute-myeloid-leukemia\
bethleham-myopathy\
covid\
marfan\
retinoblastoma\
squamous-cell-esophageal-carcinoma\
thrombocytopenia2\
urothelial-cancer

all-validate: $(patsubst %, validate-%, $(EXAMPLES))

validate-%: examples/%.json
	$(RUN) linkml-validate -s $(SRC) $<

examples/%.ttl: examples/%.json
	$(RUN) linkml-convert -s $(SRC) $< -o $@

## --------------------
## AUTO-CONVERSION FROM CONSTANTS
## --------------------
PXF_TOOLS = ../phenopacket-tools
src/linkml_phenopackets/schema/constants.yaml: $(PXF_TOOLS)/constants
	$(RUN) python -m linkml_phenopackets.utilities.ingest_constants $(PXF_TOOLS)/constants/*.tsv > $@.tmp && mv $@.tmp $@

## --------------------
## AUTO-CONVERSION FROM PROTOBUF
## --------------------

# The schema is generated from a pinned release of phenopacket-schema, so that
# `make auto deploy` always gives the same result. To move to another release,
# change PXF_VERSION together with the two pins that follow it.
PXF_VERSION = 2.0.0
PXF_GITHUB = phenopackets/phenopacket-schema
# commit of the src/vrs-protobuf submodule in the $(PXF_VERSION) tag;
# src/main/proto/ga4gh/vrs/v1/vrs.proto is a symbolic link into that submodule
VRS_PROTOBUF_COMMIT = d045bb0c65152a0cb32177dfc21148cc13d40fbe
# protobuf.version in the pom.xml of the $(PXF_VERSION) tag (google/protobuf/*.proto)
PROTOBUF_VERSION = 3.14.0

GITHUB_RAW = https://raw.githubusercontent.com
FETCH = curl --fail --silent --show-error --location --create-dirs --output

# a recipe that fails must not leave a file that looks up to date
.DELETE_ON_ERROR:

# Everything that is downloaded or generated for these pins goes into a directory
# that is named after them, so that files made for other pins are never used
PXF_BUILD = tmp/phenopacket-schema-$(PXF_VERSION)_vrs-protobuf-$(VRS_PROTOBUF_COMMIT)_protobuf-$(PROTOBUF_VERSION)
# a copy of src/main/proto of the release
PXF = $(PXF_BUILD)/src/main/proto
PXF_CORE = $(PXF)/phenopackets/schema/v2/core
PXF_GOOGLE = $(PXF)/google/protobuf
PXF_GA4GH = $(PXF)/ga4gh
PXF_VRSA = $(PXF_GA4GH)/vrsatile/v1
VRS = $(PXF_GA4GH)/vrs/v1/vrs.proto
# the modules that are generated from them
PXF_LINKML = $(PXF_BUILD)/linkml

GOOGLE_MODS = timestamp any
# the modules of phenopackets/schema/v2/core
PXF_CORE_MODS = $(filter-out $(GOOGLE_MODS) vrs vrsatile phenopackets, $(CORE_MODS))

GOOGLE_PROTOS = $(patsubst %, $(PXF_GOOGLE)/%.proto, $(GOOGLE_MODS))
PXF_PROTOS = $(patsubst %, $(PXF_CORE)/%.proto, $(PXF_CORE_MODS)) $(PXF)/phenopackets/schema/v2/phenopackets.proto $(PXF_VRSA)/vrsatile.proto

$(GOOGLE_PROTOS): $(PXF_GOOGLE)/%.proto:
	$(FETCH) $@ $(GITHUB_RAW)/protocolbuffers/protobuf/v$(PROTOBUF_VERSION)/src/google/protobuf/$*.proto

$(VRS):
	$(FETCH) $@ $(GITHUB_RAW)/ga4gh/vrs-protobuf/$(VRS_PROTOBUF_COMMIT)/schema/vrs.proto

$(PXF_PROTOS): $(PXF)/%.proto:
	$(FETCH) $@ $(GITHUB_RAW)/$(PXF_GITHUB)/$(PXF_VERSION)/src/main/proto/$*.proto

# The pages of the documentation of the release, which is its docs directory. Their
# tables give the requirement levels of the fields, and descriptions that the
# protobuf files do not have.
PXF_DOCS = $(PXF_BUILD)/docs
PXF_DOCS_INDEX = $(PXF_DOCS)/index.rst
$(PXF_DOCS_INDEX):
	mkdir -p $(PXF_BUILD)
	curl --fail --silent --show-error --location https://github.com/$(PXF_GITHUB)/archive/refs/tags/$(PXF_VERSION).tar.gz \
		| tar -xz -C $(PXF_BUILD) --strip-components=1 phenopacket-schema-$(PXF_VERSION)/docs

auto: $(patsubst %, $(PXF_LINKML)/%.yaml, $(CORE_MODS))

deploy: auto
	cp $(PXF_LINKML)/*.yaml src/linkml_phenopackets/schema/

HACK = ./util/proto2linkml.pl

# A module of phenopacket-schema is made from its protobuf file and the pages of the
# documentation. The converter also reads the files that the protobuf file imports,
# to see which of its types are enums.
PXF_IMPORTS = $(PXF_PROTOS) $(VRS) $(GOOGLE_PROTOS)

$(patsubst %, $(PXF_LINKML)/%.yaml, $(PXF_CORE_MODS)): $(PXF_LINKML)/%.yaml: $(PXF_CORE)/%.proto $(HACK) $(PXF_IMPORTS) $(PXF_DOCS_INDEX)
	mkdir -p $(@D)
	$(HACK) --docs $(PXF_DOCS) $< > $@

# The root module is the only one that states where the schema comes from: its
# `source` is the file of the release that it was generated from
$(PXF_LINKML)/phenopackets.yaml: $(PXF)/phenopackets/schema/v2/phenopackets.proto $(HACK) $(PXF_IMPORTS) $(PXF_DOCS_INDEX)
	mkdir -p $(@D)
	$(HACK) --docs $(PXF_DOCS) --source https://github.com/$(PXF_GITHUB)/blob/$(PXF_VERSION)/src/main/proto/phenopackets/schema/v2/phenopackets.proto $< > $@

$(PXF_LINKML)/vrsatile.yaml: $(PXF_VRSA)/vrsatile.proto $(HACK) $(PXF_IMPORTS) $(PXF_DOCS_INDEX)
	mkdir -p $(@D)
	$(HACK) --docs $(PXF_DOCS) $< > $@

$(PXF_LINKML)/vrs.yaml: $(VRS) $(HACK)
	mkdir -p $(@D)
	$(HACK) $< > $@

$(patsubst %, $(PXF_LINKML)/%.yaml, $(GOOGLE_MODS)): $(PXF_LINKML)/%.yaml: $(PXF_GOOGLE)/%.proto $(HACK)
	mkdir -p $(@D)
	$(HACK) $< > $@

# The protobuf descriptors of the release as compiled by protoc. The test suite
# compares the schema with this file, see tests/test_schema. It only has to be
# built again when one of the pins changes. This needs grpcio-tools, which is not
# a dependency of this project.
PROTOC_PYTHON = uv run --no-project --with grpcio-tools python
PXF_DESCRIPTORS = tests/input/phenopacket-schema-$(PXF_VERSION)/descriptors.json
PXF_DOCUMENTATION = tests/input/phenopacket-schema-$(PXF_VERSION)/documentation.json
descriptors: $(PXF_DESCRIPTORS) $(PXF_DOCUMENTATION)
$(PXF_DESCRIPTORS): $(PXF_PROTOS) $(GOOGLE_PROTOS) $(VRS) util/proto_inventory.py
	mkdir -p $(@D)
	$(PROTOC_PYTHON) util/proto_inventory.py $(PXF) $@ phenopackets/schema/v2/phenopackets.proto phenopackets/schema/v2/core/genome.proto

# The tables of the documentation pages of the release as read by docutils, which
# is installed with LinkML. The test suite compares the schema with this file as
# well. Like the descriptors, it only has to be built again when a pin changes.
$(PXF_DOCUMENTATION): $(PXF_DOCS_INDEX) util/doc_inventory.py
	mkdir -p $(@D)
	$(RUN) python util/doc_inventory.py $(PXF_DOCS) $@
