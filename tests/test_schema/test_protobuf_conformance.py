# -*- coding: utf-8 -*-
"""Check that the LinkML schema is in sync with the phenopacket-schema release.

The reference is ``tests/input/phenopacket-schema-<release>/descriptors.json``:
everything that the protobuf files of the release define, as compiled by protoc
(see ``util/proto_inventory.py`` and ``make descriptors``). The release is the
one that the root module names as its ``source``. The tests fail when the schema
and the release drift apart, in either direction.

They also document how protobuf is translated to LinkML:

* a protobuf file is a module with the same name, which imports the modules of
  the files that the protobuf file imports
* a message is a class with the same name. A nested message has its simple name
  (``Pedigree.Person`` is ``Person``) unless that name is used by more than one
  message, in which case the names of the enclosing messages are prepended
  (``Haplotype.Member`` is ``HaplotypeMember``)
* a field is an attribute named after the JSON name of the field, with the field
  number as its ``rank`` annotation
* ``repeated`` fields are multivalued, and message fields are always inlined
* a ``map<string, string>`` field is a multivalued attribute that is inlined as
  a dictionary of ``DictionaryEntry`` objects
* ``google.protobuf.Timestamp`` and ``google.protobuf.Any`` fields are strings
* a ``oneof`` is a rule annotated with the name of the oneof, which says that
  exactly one of its fields is required
* an enum is an enum with the same values, in the same order, each with its
  number as ``rank`` annotation
* a comment above an element (or else the one behind it) is its documentation.
  The other comments are kept as comments.
* the documentation is the description of the element, without what
  phenopacket-schema writes in a fixed form and LinkML has a slot for:

  * ``REQUIRED`` makes an attribute required. Like ``OPTIONAL``, it is left out
    of the description when it is a line of its own or ends a line
  * ``FHIR mapping: Condition.onset`` is a mapping to ``FHIR:Condition.onset``,
    and ``ARGO mapping donor::vital_status`` one to ``ARGO:donor.vital_status``.
    The only mapping to a vocabulary is an exact mapping. Several mappings to the
    same vocabulary are narrow mappings, and one that the comment qualifies
    (``Condition or Observation``, ``see also Coding``, a remark) is a related
    mapping. A mapping that cannot be written as a CURIE is a comment
  * a link on a line of its own, after ``See``, or behind the target of a
    mapping is in ``see_also``. So is a link within a sentence, which stays in
    the description as well
  * ``e.g.``, ``For example`` and ``Examples:`` introduce examples when what
    follows are values of the attribute. An example of an ontology class has the
    class as its ``object``
  * a ``Note ...`` or ``*CAUTION* ...`` that ends the description is a comment
  * another name of the element, as in ``(aka term, concept)``, is an alias, and
    stays in the description as well

  The comments of ``google/protobuf/*.proto`` are descriptions as they are.

The second reference is ``documentation.json`` in the same directory: the tables
of the documentation pages of the release, as read by docutils (see
``util/doc_inventory.py``). A page describes an element in a section that is
named after it, with a table of its fields or values. The schema takes from the
pages what the protobuf files do not say:

* a field is required when its row has a multiplicity of ``1..1`` or ``1..*``, or
  says ``REQUIRED``. An enum or a boolean is not required: protobuf leaves it out
  of JSON when it has its default value, and the command line tool of the
  phenopacket-tools validator writes it back before it checks a file.
  ``MetaData.resources`` is not required either: that validator does not require it
* a field is recommended when its row says ``RECOMMENDED``
* a field or an enum value whose comment leaves the description empty has the
  description of its row, without the requirement level. A message has the first
  paragraph of its section. A link in that text is in ``see_also``
"""
import json
import re
import unittest
from collections import Counter

import yaml
from jsonasobj2 import as_dict
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView

from linkml_phenopackets.datamodel import MAIN_SCHEMA_PATH, SCHEMA_DIRECTORY
from tests import INPUT_PATH

SCHEMA_ID_BASE = "https://w3id.org/linkml/phenopackets/"

# Modules that are not generated from protobuf
CURATED_MODULES = ["cv_terms", "constants"]

SCALAR_RANGES = {
    "string": "string",
    "bytes": "string",
    "bool": "boolean",
    "double": "double",
    "float": "float",
    "int32": "integer",
    "int64": "integer",
    "uint32": "integer",
    "uint64": "integer",
}

# Well known types are flattened to strings. In the protobuf JSON mapping a
# Timestamp is an RFC 3339 string.
WELL_KNOWN_TYPE_RANGES = {
    "google.protobuf.Timestamp": "string",
    "google.protobuf.Any": "string",
}

MAP_ENTRY_CLASS = "DictionaryEntry"

# The `source` of the root module is the file of the release that it was
# generated from. This is the only place where the schema states its release.
ROOT_SOURCE = re.compile(
    r"https://github\.com/phenopackets/phenopacket-schema/blob/([^/]+)"
    r"/src/main/proto/phenopackets/schema/v2/phenopackets\.proto"
)


# The requirement level of a field, as its comment gives it
REQUIREMENT_LEVELS = {"REQUIRED", "OPTIONAL"}

# Words of a comment that are in the schema as something other than text: they
# say what a line is (FHIR mapping: X, See <link>, e.g. X), or join what a line
# lists (X or Y, <link> and <link>, "X" for ...).
KEYWORDS = REQUIREMENT_LEVELS | {
    "mapping",
    "See", "see", "also", "and",
    "e", "g", "E", "For", "example", "Example", "Examples",
    "or", "for",
}


# The requirement levels that a row of a documentation table can give
PAGE_LEVELS = r"\s*\b(?:REQUIRED|RECOMMENDED)\b[.,!]?"

# Rows of the documentation tables that name a field differently from the protobuf file
PAGE_FIELDS = {
    ("TherapeuticRegimen", "status"): "regimen_status",
    ("VariantInterpretation", "variant"): "variation_descriptor",
}

# The pages give this field a multiplicity of 1..* without calling it REQUIRED, and
# the validator of phenopacket-tools does not require it
PAGE_OPTIONAL = {("MetaData", "resources")}

# Sections with a table of fields for which the release has no message
PAGES_WITHOUT_MESSAGE = {"Exposure", "Pharmaceutical treatment"}


def normalize(text):
    """Collapse whitespace, which differs between protoc and the schema."""
    return " ".join((text or "").split())


def words(text):
    """The words of a text, without the punctuation between them."""
    return re.findall(r"\w+", text or "")


def in_order(part, whole):
    """Whether the words of `part` all occur in `whole`, in the same order."""
    rest = iter(whole)
    return all(word in rest for word in part)


def links(text):
    """The links in a text, without the brackets, quotes and punctuation around them."""
    return {word.strip("()'\",.;:") for word in (text or "").split() if "://" in word}


def module_name(proto_file):
    """phenopackets/schema/v2/core/base.proto => base"""
    return proto_file.split("/")[-1].replace(".proto", "")


def page_text(table, row):
    """What a row of a documentation table says about its field or value.

    This is the last column. A csv-table gives a row more cells when the text has a comma.
    """
    column = next(i for i, name in enumerate(table["header"]) if name in ("Description", "Definition"))
    return ", ".join(cell for cell in row["cells"][column:] if cell)


def page_description(table, row, has_level=False):
    """The description that a row gives, with the links in it.

    The requirement level of a field is not a part of it, and a text that only
    refers to the rest of the page ("see text") is not a description.
    """
    text = page_text(table, row)
    if has_level:
        text = re.sub(PAGE_LEVELS, "", text).strip()
    if re.fullmatch(r"see text\.?", text, flags=re.IGNORECASE):
        return {"text": "", "links": []}
    return {"text": text, "links": row["links"]}


def page_level(table, row):
    """Whether a row of a table of fields says that the field is required, and recommended."""
    multiplicity = row["cells"][table["header"].index("Multiplicity")]
    levels = words(page_text(table, row))
    return multiplicity.startswith("1..") or "REQUIRED" in levels, "RECOMMENDED" in levels


def annotation(element, tag):
    annotations = element.annotations
    if not annotations or tag not in annotations:
        return None
    return annotations[tag].value


class TestProtobufConformance(unittest.TestCase):
    """Compare the schema with the protobuf descriptors of the release."""

    @classmethod
    def setUpClass(cls):
        cls.sv = SchemaView(str(MAIN_SCHEMA_PATH))
        source = cls.sv.schema.source
        release = ROOT_SOURCE.fullmatch(source or "")
        if not release:
            raise AssertionError(
                f"the source of the root module is {source}, "
                "expected the phenopackets.proto file of a phenopacket-schema release"
            )
        path = INPUT_PATH / f"phenopacket-schema-{release.group(1)}" / "descriptors.json"
        with open(path) as stream:
            cls.proto = json.load(stream)
        cls.messages = cls.proto["messages"]
        cls.enums = cls.proto["enums"]
        cls.classes = cls.sv.all_classes()
        simple_names = Counter(m["name"] for m in cls.messages.values())
        cls.class_names = {}
        for name, message in cls.messages.items():
            class_name = message["name"]
            if simple_names[class_name] > 1:
                parent = message["parent"]
                while parent:
                    class_name = cls.messages[parent]["name"] + class_name
                    parent = cls.messages[parent]["parent"]
            cls.class_names[name] = class_name
        path = INPUT_PATH / f"phenopacket-schema-{release.group(1)}" / "documentation.json"
        with open(path) as stream:
            tables = json.load(stream)["tables"]
        # the tables of the fields of a message and of the values of an enum, by the
        # title of their section; the other tables list ontology terms
        cls.pages = {}
        for table in tables:
            if table["header"] and table["header"][0] in ("Field", "Name"):
                if table["section"] in cls.pages:
                    raise AssertionError(f"more than one table describes {table['section']}")
                cls.pages[table["section"]] = table

    def assertNoProblems(self, problems):
        self.assertEqual([], problems, "\n" + "\n".join(problems))

    def expected_range(self, field):
        if field["kind"] == "scalar":
            return SCALAR_RANGES[field["type"]]
        if field["kind"] == "map":
            self.assertEqual("map<string, string>", field["type"])
            return MAP_ENTRY_CLASS
        if field["type"] in WELL_KNOWN_TYPE_RANGES:
            return WELL_KNOWN_TYPE_RANGES[field["type"]]
        if field["kind"] == "message":
            return self.class_names[field["type"]]
        return self.enums[field["type"]]["name"]

    def test_modules(self):
        """Each protobuf file is a module that imports what the file imports."""
        problems = []
        for proto_file, file in self.proto["files"].items():
            name = module_name(proto_file)
            path = SCHEMA_DIRECTORY / f"{name}.yaml"
            if not path.exists():
                problems.append(f"{proto_file}: no module {name}")
                continue
            with open(path) as stream:
                module = yaml.safe_load(stream)
            if module["id"] != SCHEMA_ID_BASE + name:
                problems.append(f"{name}: id is {module['id']}")
            expected = sorted(module_name(d) for d in file["dependencies"])
            imports = sorted(
                i for i in module["imports"] if i != "linkml:types" and i not in CURATED_MODULES
            )
            if imports != expected:
                problems.append(f"{name}: imports {imports}, {proto_file} imports {expected}")
            # everything in a generated module is a class or an enum
            for section in ["slots", "types", "subsets"]:
                if module.get(section):
                    problems.append(f"{name}: defines {section} {sorted(module[section])}")
        modules = {path.stem for path in SCHEMA_DIRECTORY.glob("*.yaml")}
        expected = {module_name(f) for f in self.proto["files"]} | set(CURATED_MODULES)
        if modules != expected:
            problems.append(f"modules {sorted(modules)}, expected {sorted(expected)}")
        self.assertNoProblems(problems)

    def test_classes(self):
        """Every message is a class, and every class is a message."""
        problems = []
        self.assertEqual(
            len(self.class_names),
            len(set(self.class_names.values())),
            "two messages are translated to the same class",
        )
        for name, message in self.messages.items():
            class_name = self.class_names[name]
            if class_name not in self.classes:
                problems.append(f"{name}: no class {class_name}")
                continue
            expected = SCHEMA_ID_BASE + module_name(message["file"])
            if self.classes[class_name].from_schema != expected:
                problems.append(f"{class_name}: is not defined in {expected}")
        extra = set(self.classes) - set(self.class_names.values()) - {MAP_ENTRY_CLASS}
        if extra:
            problems.append(f"classes that are not a message: {sorted(extra)}")
        self.assertNoProblems(problems)

    def test_attributes(self):
        """Every field is an attribute with the same name, type and cardinality."""
        problems = []
        for name, message in self.messages.items():
            class_name = self.class_names[name]
            attributes = set(self.sv.class_slots(class_name))
            expected = {f["json_name"] for f in message["fields"]}
            if attributes != expected:
                problems.append(
                    f"{class_name}: attributes {sorted(attributes)}, fields {sorted(expected)}"
                )
            for field in message["fields"]:
                attribute_name = field["json_name"]
                if attribute_name not in attributes:
                    continue
                where = f"{class_name}.{attribute_name}"
                slot = self.sv.induced_slot(attribute_name, class_name)
                if str(annotation(slot, "rank")) != str(field["number"]):
                    problems.append(f"{where}: rank is not field number {field['number']}")
                expected_range = self.expected_range(field)
                if slot.range != expected_range:
                    problems.append(f"{where}: range {slot.range}, expected {expected_range}")
                is_map = field["kind"] == "map"
                if bool(slot.multivalued) != (field["repeated"] or is_map):
                    problems.append(f"{where}: multivalued is {slot.multivalued}")
                if bool(slot.deprecated) != field["deprecated"]:
                    problems.append(f"{where}: deprecated is {slot.deprecated}")
                if expected_range in self.classes:
                    # protobuf messages contain other messages, they never refer to them
                    if not self.sv.is_inlined(slot):
                        problems.append(f"{where}: is not inlined")
                    has_key = self.sv.get_identifier_slot(expected_range, use_key=True)
                    if is_map and (slot.inlined_as_list or not has_key):
                        problems.append(f"{where}: map is not inlined as a dictionary")
                    if field["repeated"] and has_key and not slot.inlined_as_list:
                        problems.append(f"{where}: repeated field is not inlined as a list")
        self.assertNoProblems(problems)

    def test_map_entry(self):
        """A protobuf map<string, string> is a list of entries with a key and a value."""
        attributes = self.sv.class_induced_slots(MAP_ENTRY_CLASS)
        self.assertCountEqual(["key", "value"], [a.name for a in attributes])
        self.assertEqual("key", self.sv.get_identifier_slot(MAP_ENTRY_CLASS, use_key=True).name)
        for attribute in attributes:
            self.assertEqual("string", attribute.range)

    def test_oneofs(self):
        """Every oneof is a rule, and every rule is a oneof."""
        problems = []
        for name, message in self.messages.items():
            class_name = self.class_names[name]
            expected = {
                oneof["name"]: sorted(
                    f["json_name"] for f in message["fields"] if f["oneof"] == oneof["name"]
                )
                for oneof in message["oneofs"]
            }
            rules = {}
            for rule in self.classes[class_name].rules:
                members = []
                # each alternative of the rule requires one field of the oneof
                for alternative in rule.postconditions.exactly_one_of:
                    conditions = alternative.slot_conditions
                    if len(conditions) != 1 or any(c.required is not True for c in conditions.values()):
                        problems.append(f"{class_name}: unexpected alternative {alternative}")
                    members.extend(conditions)
                rules[annotation(rule, "oneof")] = sorted(members)
            if rules != expected:
                problems.append(f"{class_name}: rules {rules}, oneofs {expected}")
        self.assertNoProblems(problems)

    def test_enums(self):
        """Every enum has the same values, in the same order, with the same numbers."""
        problems = []
        all_enums = self.sv.all_enums()
        for name, enum in self.enums.items():
            if enum["name"] not in all_enums:
                problems.append(f"{name}: no enum {enum['name']}")
                continue
            definition = all_enums[enum["name"]]
            expected = SCHEMA_ID_BASE + module_name(enum["file"])
            if definition.from_schema != expected:
                problems.append(f"{enum['name']}: is not defined in {expected}")
            values = [(v["name"], str(v["number"]), v["deprecated"]) for v in enum["values"]]
            permissible_values = [
                (text, str(annotation(pv, "rank")), bool(pv.deprecated))
                for text, pv in definition.permissible_values.items()
            ]
            if permissible_values != values:
                problems.append(f"{enum['name']}: {permissible_values}, expected {values}")
        curated = [SCHEMA_ID_BASE + module for module in CURATED_MODULES]
        generated = {n for n, e in all_enums.items() if e.from_schema not in curated}
        extra = generated - {enum["name"] for enum in self.enums.values()}
        if extra:
            problems.append(f"enums that are not a protobuf enum: {sorted(extra)}")
        self.assertEqual(
            len(self.enums),
            len({e["name"] for e in self.enums.values()}),
            "two protobuf enums have the same name",
        )
        self.assertNoProblems(problems)

    def check_documentation(self, where, element, comments, problems, is_block=False, page=None):
        """Compare an element with the comments that protoc attaches to it.

        The comment above an element (or else the one behind it) is its
        documentation. The other comments are kept as comments. A message, an enum
        or a oneof can have more comments than these: protoc does not attach the
        comments at the end of a block to anything, and the schema keeps them.

        The documentation is the description, unless parts of it are in other
        slots. The description and those parts then add up to the documentation:
        nothing is added, and nothing but the keywords is lost.

        When that leaves no description, the description is what the documentation
        page says about the element (`page`: the text, and the links in it).
        """
        leading = normalize(comments["leading"])
        trailing = normalize(comments["trailing"])
        documentation = leading or trailing
        description = normalize(element.description)

        expected = [normalize(c) for c in comments["detached"]]
        if leading and trailing:
            expected.append(trailing)
        others = [normalize(c) for c in element.comments]
        for comment in filter(None, expected):
            if comment in others:
                others.remove(comment)
            else:
                problems.append(f"{where}: comment {comment!r} is missing")
        # what is left are parts of the documentation and, in a block, the comments at its end
        remarks = [c for c in others if c in documentation]
        if not is_block and others != remarks:
            unknown = [c for c in others if c not in remarks]
            problems.append(f"{where}: comments {unknown} are not in the protobuf file")
        if re.search(r"\b(FHIR|ARGO) mapping\b", description):
            problems.append(f"{where}: the description has a mapping: {description!r}")

        mappings = [*element.exact_mappings, *element.narrow_mappings, *element.related_mappings]
        examples = [
            text
            for example in element.examples
            for text in [example.value, example.description, *as_dict(example.object or {}).values()]
            if text is not None
        ]
        see_also = list(element.see_also)
        parts = [*remarks, *mappings, *see_also, *element.aliases, *examples]
        if page is not None:
            # the words of the comment that are in no other slot are its description
            rest = Counter(words(documentation)) - Counter(word for text in parts for word in words(text))
            if not set(rest) - KEYWORDS:
                if words(description) != words(page["text"]):
                    problems.append(f"{where}: description {description!r}, the page says {page['text']!r}")
                page_links = [link for link in page["links"] if "://" in link]
                for link in page_links:
                    if link not in see_also:
                        problems.append(f"{where}: link {link!r} of the page is not in see_also")
                # what follows is about the comment, which the description is not taken from
                description = ""
                from_page = set(page_links) - links(documentation)
                see_also = [link for link in see_also if link not in from_page]
                parts = [*remarks, *mappings, *see_also, *element.aliases, *examples]
        if not parts and not REQUIREMENT_LEVELS & set(words(documentation)):
            if description != documentation:
                problems.append(f"{where}: description {description!r}, expected {documentation!r}")
            return

        # nothing is added
        if not in_order(words(description), words(documentation)):
            problems.append(f"{where}: description {description!r} is not taken from {documentation!r}")
        for link in see_also:
            # the whole link, as it is written: FHIR has #Condition.onset_x_ for onset[x]
            if link not in links(documentation):
                problems.append(f"{where}: link {link!r} is not in {documentation!r}")
        for text in examples:
            if text not in documentation:
                problems.append(f"{where}: {text!r} is not in {documentation!r}")
        for alias in element.aliases:
            if alias not in words(documentation):
                problems.append(f"{where}: alias {alias!r} is not in {documentation!r}")
        for mapping in mappings:
            # ARGO mapping donor::vital_status is ARGO:donor.vital_status
            vocabulary, _, target = mapping.partition(":")
            if vocabulary not in words(documentation) or target not in documentation.replace("::", "."):
                problems.append(f"{where}: mapping {mapping} is not in {documentation!r}")

        # nothing is lost
        kept = Counter(word for text in [description, *parts] for word in words(text))
        lost = set(Counter(words(documentation)) - kept) - KEYWORDS
        if lost:
            problems.append(f"{where}: {sorted(lost)} of {documentation!r} are lost")

        # one mapping to a vocabulary is exact, several are narrow
        for vocabulary in {mapping.split(":")[0] for mapping in mappings}:
            exact, narrow = (
                [mapping for mapping in slot if mapping.startswith(vocabulary + ":")]
                for slot in (element.exact_mappings, element.narrow_mappings)
            )
            if len(exact) > 1 or len(narrow) == 1 or (exact and narrow):
                problems.append(f"{where}: exact mappings {exact}, narrow mappings {narrow}")

    def page_rows(self, section, kind):
        """The table of the fields ("Field") or values ("Name") of an element, and its rows by name."""
        table = self.pages.get(section)
        if table is None or table["header"][0] != kind:
            return None, {}
        return table, {PAGE_FIELDS.get((section, row["cells"][0]), row["cells"][0]): row for row in table["rows"]}

    def test_pages(self):
        """Every table of fields or values in the documentation is that of a message or an enum."""
        problems = []
        messages = {class_name: self.messages[name] for name, class_name in self.class_names.items()}
        enums = {enum["name"]: enum for enum in self.enums.values()}
        for section, table in self.pages.items():
            if section in PAGES_WITHOUT_MESSAGE:
                if section in messages:
                    problems.append(f"{section}: is a message of the release")
                continue
            if table["header"][0] == "Field":
                if section not in messages:
                    problems.append(f"{table['page']}: no message {section}")
                    continue
                message = messages[section]
                # a row is a field, or a oneof, which is a rule
                known = {f["name"] for f in message["fields"]} | {o["name"] for o in message["oneofs"]}
            else:
                if section not in enums:
                    problems.append(f"{table['page']}: no enum {section}")
                    continue
                known = {value["name"] for value in enums[section]["values"]}
            _, rows = self.page_rows(section, table["header"][0])
            if set(rows) - known:
                problems.append(f"{table['page']}: {section} has no {sorted(set(rows) - known)}")
        # the exceptions are about rows that the tables have
        for section, name in [*PAGE_FIELDS, *PAGE_OPTIONAL]:
            table = self.pages.get(section, {"rows": []})
            row = [row for row in table["rows"] if row["cells"][0] == name]
            if not row:
                problems.append(f"{section}.{name}: is not a row of a table of the documentation")
            elif (section, name) in PAGE_OPTIONAL and not page_level(table, row[0])[0]:
                problems.append(f"{section}.{name}: the documentation does not require it")
        problems.extend(
            f"{section}: has no table in the documentation" for section in PAGES_WITHOUT_MESSAGE - set(self.pages)
        )
        self.assertNoProblems(problems)

    def test_documentation(self):
        """Comments in the protobuf files are the documentation of the schema.

        The documentation pages add the requirement levels, and the descriptions
        that the comments do not give.
        """
        problems = []
        for name, message in self.messages.items():
            class_name = self.class_names[name]
            definition = self.classes[class_name]
            table, rows = self.page_rows(class_name, "Field")
            introduction = None
            if table:
                # the first paragraph of the section of the message
                introduction = (table["introduction"] or [{"text": "", "links": []}])[0]
            self.check_documentation(
                class_name, definition, message["comments"], problems, is_block=True, page=introduction
            )
            for field in message["fields"]:
                where = f"{class_name}.{field['json_name']}"
                slot = self.sv.induced_slot(field["json_name"], class_name)
                row = rows.get(field["name"])
                page = page_description(table, row, has_level=True) if row else None
                self.check_documentation(where, slot, field["comments"], problems, page=page)
                documentation = field["comments"]["leading"] or field["comments"]["trailing"]
                required, recommended = "REQUIRED" in documentation, False
                if row:
                    on_page, recommended = page_level(table, row)
                    # protobuf leaves an enum or a boolean out of JSON when it has its default value
                    has_default = field["kind"] == "enum" or field["type"] == "bool"
                    if on_page and not has_default and (class_name, field["name"]) not in PAGE_OPTIONAL:
                        required = True
                if bool(slot.required) != required:
                    problems.append(f"{where}: required is {slot.required}")
                if bool(slot.recommended) != (recommended and not required):
                    problems.append(f"{where}: recommended is {slot.recommended}")
            rules = {annotation(rule, "oneof"): rule for rule in definition.rules}
            for oneof in message["oneofs"]:
                where = f"{class_name} oneof {oneof['name']}"
                self.check_documentation(
                    where, rules[oneof["name"]], oneof["comments"], problems, is_block=True
                )
        all_enums = self.sv.all_enums()
        for enum in self.enums.values():
            definition = all_enums[enum["name"]]
            self.check_documentation(enum["name"], definition, enum["comments"], problems, is_block=True)
            table, rows = self.page_rows(enum["name"], "Name")
            for value in enum["values"]:
                where = f"{enum['name']}.{value['name']}"
                pv = definition.permissible_values[value["name"]]
                row = rows.get(value["name"])
                page = page_description(table, row) if row else None
                self.check_documentation(where, pv, value["comments"], problems, page=page)
        self.assertNoProblems(problems)

    def test_examples(self):
        """An example of an attribute is a value of that attribute."""
        validator = Validator(
            str(MAIN_SCHEMA_PATH),
            validation_plugins=[JsonschemaValidationPlugin(closed=True)],
        )
        problems = []
        for class_name in self.classes:
            for slot in self.sv.class_induced_slots(class_name):
                for example in slot.examples:
                    where = f"{class_name}.{slot.name}: example {example.value}"
                    if slot.range not in self.classes:
                        # the value is the example
                        if example.object is not None:
                            problems.append(f"{where}: has an object, but the range is {slot.range}")
                        continue
                    if example.object is None:
                        problems.append(f"{where}: has no object of class {slot.range}")
                        continue
                    report = validator.validate(as_dict(example.object), slot.range)
                    problems.extend(f"{where}: {result.message}" for result in report.results)
        self.assertNoProblems(problems)


if __name__ == "__main__":
    unittest.main()
