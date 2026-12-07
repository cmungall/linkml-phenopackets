"""Read the documentation pages of phenopacket-schema and write their tables to a JSON file.

    python util/doc_inventory.py DOCS_DIR OUT.json

DOCS_DIR is the ``docs`` directory of a phenopacket-schema release. A page describes
an element with a table of its fields (Field, Type, Multiplicity, Description) or, for
an enumeration, of its values (Name, Ordinal, Description). The output lists every
table of every page with the title of the section that it is in, which is the name of
the element, and the paragraphs that introduce it in that section.

The pages are read with docutils, the reference implementation of reStructuredText.
All text is plain text: a link is its text, with its target listed next to it, and a
``:ref:`` to another section is the title of that section. This is the reference that
``tests/test_schema`` compares the LinkML schema with, next to the protobuf
descriptors, so that what the schema takes from the pages cannot drift from them.

Requires ``docutils``, which is installed with LinkML. It is normally run with
``make descriptors``.
"""
import json
import re
import sys
from pathlib import Path

from docutils import nodes
from docutils.core import publish_doctree
from docutils.parsers.rst import roles

# The pages are read, never executed: no files are included and no raw markup is passed on.
# The title of a page stays the title of a section, which is the element that the page describes.
SETTINGS = {
    "report_level": 5,
    "halt_level": 5,
    "file_insertion_enabled": False,
    "raw_enabled": False,
    "warning_stream": False,
    "doctitle_xform": False,
}

# The heading that the pages put between the introduction of an element and its table
DATA_MODEL = "data model"


class ref(nodes.Inline, nodes.TextElement):
    """A Sphinx reference to a label: :ref:`label` or :ref:`text <label>`."""


def ref_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    explicit = re.fullmatch(r"(.*?)\s*<([^<>]+)>", text, flags=re.S)
    title, target = (explicit.group(1), explicit.group(2)) if explicit else (None, text)
    return [ref(rawtext, title or target, target=nodes.fully_normalize_name(target), explicit=bool(explicit))], []


roles.register_local_role("ref", ref_role)


def text_of(node, labels, links=None):
    """The text of a paragraph or of a table cell, on one line."""
    parts = []

    def visit(child):
        if isinstance(child, nodes.Text):
            parts.append(child.astext())
        elif isinstance(child, ref):
            # a label that no section has is shown as it is written, as Sphinx does
            parts.append(child.astext() if child["explicit"] else labels.get(child["target"], child.astext()))
        elif isinstance(child, nodes.system_message):
            return
        else:
            if isinstance(child, nodes.reference) and child.get("refuri") and links is not None:
                links.append(child["refuri"])
            for grandchild in child.children:
                visit(grandchild)

    visit(node)
    return " ".join("".join(parts).split())


def title_of(section):
    return " ".join(section.next_node(nodes.title).astext().split())


def element_section(table):
    """The section that a table describes: the innermost one that is not called Data model."""
    parent = table.parent
    while parent is not None:
        if isinstance(parent, nodes.section) and title_of(parent).lower() != DATA_MODEL:
            return parent
        parent = parent.parent
    return None


def introduction(section, table, labels):
    """The paragraphs of a section that precede its table."""
    paragraphs = []
    for child in section.children:
        if child is table or any(found is table for found in child.findall(nodes.table)):
            break
        if isinstance(child, nodes.paragraph):
            links = []
            text = text_of(child, labels, links)
            if text.lower() != DATA_MODEL:
                paragraphs.append({"text": text, "links": links})
    return paragraphs


def rows_of(part, labels):
    rows = []
    for row in part.findall(nodes.row) if part is not None else []:
        links = []
        cells = [text_of(entry, labels, links) for entry in row.findall(nodes.entry)]
        rows.append({"cells": cells, "links": links})
    return rows


def inventory(docs):
    doctrees = {}
    for path in sorted(Path(docs).glob("*.rst")):
        source = path.read_text(encoding="utf-8")
        doctrees[path.name] = publish_doctree(source, source_path=path.name, settings_overrides=SETTINGS)
    # a label in front of a heading is a name of that section
    labels = {}
    for doctree in doctrees.values():
        for section in doctree.findall(nodes.section):
            for name in section["names"]:
                labels[name] = title_of(section)
    tables = []
    for page, doctree in doctrees.items():
        for table in doctree.findall(nodes.table):
            section = element_section(table)
            header = rows_of(table.next_node(nodes.thead), labels)
            tables.append({
                "page": page,
                "section": title_of(section) if section is not None else None,
                "introduction": introduction(section, table, labels) if section is not None else [],
                "header": header[0]["cells"] if header else [],
                "rows": rows_of(table.next_node(nodes.tbody), labels),
            })
    return {"tables": tables}


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    docs, out = sys.argv[1:]
    inv = inventory(docs)
    with open(out, "w") as stream:
        json.dump(inv, stream, indent=1, sort_keys=True)
        stream.write("\n")
    print(f"{out}: {len(inv['tables'])} tables", file=sys.stderr)


if __name__ == "__main__":
    main()
