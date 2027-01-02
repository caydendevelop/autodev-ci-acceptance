"""Static checks for the Linux worker. Only the macOS CI guest runs Swift."""
from pathlib import Path
import re
import unittest


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.source = Path("Sources/ReadoutKit/Readout.swift").read_text(encoding="utf-8")

    def test_public_signature(self):
        self.assertIn("public static func label(_ value: Int) -> String", self.source)

    def test_labels(self):
        for label in ("LOW", "OK", "HIGH", "FULL"):
            self.assertIn(f'"{label}"', self.source)

    def test_no_dependencies(self):
        self.assertIsNone(re.search(r"(?m)^\s*import\s", self.source))
