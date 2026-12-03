# -*- coding: utf-8 -*-
import os
import sys
from unittest import mock

from click.testing import CliRunner

from linkml_phenopackets.cli import main as p3
from linkml_phenopackets.cli.cli import main
from tests import INPUT_EXAMPLES_PATH, INPUT_PATH

"""Test the module can be imported."""

import unittest

EXAMPLE_PACKET = str(INPUT_PATH / "Phenopacket-migrate-example.yaml")
TEST_ONTOLOGY = str(INPUT_PATH / "hp-subset.obo")


class TestCreate(unittest.TestCase):
    """A test case for create tests."""

    def setUp(self) -> None:
        self.runner = CliRunner()

    def test_main_help(self):
        result = self.runner.invoke(main, ["--help"])
        out = result.stdout
        self.assertEqual(result.exit_code, 0)
        cases = [
            ("migrate-obsoletes", "OntologyClass"),
        ]
        for command, expected in cases:
            self.assertIn(command, out)
            result = self.runner.invoke(main, [command, "--help"])
            cmd_out = result.stdout
            self.assertEqual(result.exit_code, 0)
            self.assertIn(expected, cmd_out)

    def test_migrate_obsoletes(self):
        args = ["migrate-obsoletes", EXAMPLE_PACKET, "--ontology", TEST_ONTOLOGY]
        result = self.runner.invoke(main, args)
        out = result.stdout
        print(out)
        print(result.stderr)
        self.assertEqual(result.exit_code, 0)
        print(out)

    def test_update_labels(self):
        args = ["update-labels", EXAMPLE_PACKET, "--ontology", TEST_ONTOLOGY]
        result = self.runner.invoke(main, args)
        out = result.stdout
        print(out)
        print(result.stderr)
        self.assertEqual(result.exit_code, 0)

    def test_hint_without_tools(self):
        """Without the packages of the `tools` extra, p3 says how to install them."""
        # as if oaklib is not installed; patch.dict puts the modules back afterwards
        with mock.patch.dict(sys.modules, {"oaklib": None}):
            del sys.modules["linkml_phenopackets.cli.cli"]
            with self.assertRaises(SystemExit) as raised:
                p3()
        self.assertIn("linkml-phenopackets[tools]", str(raised.exception))
