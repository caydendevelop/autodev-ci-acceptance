"""Additional integer boundary cases for the public arithmetic fixture."""

import unittest

from calc import add, multiply


class IntegerBoundaryTests(unittest.TestCase):
    def test_opposites_cancel(self):
        self.assertEqual(add(-73, 73), 0)

    def test_product_keeps_integer_precision(self):
        self.assertEqual(multiply(2**53 + 1, 3), 27021597764222979)
