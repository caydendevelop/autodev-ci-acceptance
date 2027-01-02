import unittest

from checklist import complete


class ChecklistTests(unittest.TestCase):
    def test_normal(self):
        self.assertIs(complete('HEADER\nLOCAL'), True)

    def test_one(self):
        self.assertIs(complete('HEADER\nLOCAL\nA'), True)

    def test_any_order(self):
        self.assertIs(complete('HEADER\nLOCAL\nD\nB\nA\nC'), True)

    def test_trim(self):
        self.assertIs(complete('  \n  HEADER  \n\n  LOCAL \n  C  \n\n  A  \n  '), True)

    def test_crlf(self):
        self.assertIs(complete('HEADER\r\nLOCAL\r\n\r\n  B  \r\nD\r\n'), True)

    def test_empty(self):
        self.assertIs(complete(''), False)

    def test_only_header(self):
        self.assertIs(complete('HEADER'), False)

    def test_missing_local(self):
        self.assertIs(complete('HEADER\nA\nC'), False)

    def test_reversed(self):
        self.assertIs(complete('LOCAL\nHEADER\nA'), False)

    def test_repeat(self):
        self.assertIs(complete('HEADER\nLOCAL\nB\nA\nB'), False)

    def test_unknown(self):
        self.assertIs(complete('HEADER\nLOCAL\nA\nE'), False)

    def test_lowercase(self):
        self.assertIs(complete('HEADER\nLOCAL\na'), False)
