"""A static contract check for the Linux worker. The macOS VM exercises Swift."""
from pathlib import Path
import re
import unittest


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.source = Path("Sources/GaugeKit/Gauge.swift").read_text(encoding="utf-8")

    def test_public_signature(self):
        self.assertIn("public static func percent(_ value: Int) -> Int", self.source)

    def test_limits_are_explicit(self):
        self.assertRegex(self.source, r"\b0\b")
        self.assertRegex(self.source, r"\b100\b")

    def test_no_dependencies(self):
        self.assertIsNone(re.search(r"(?m)^\s*import\s", self.source))
