"""Real-boundary test that resolves the missing evidence.

Copy into tests/ to see it fail against the shipped converter, then pass once
the formula is corrected. Note that -40 is a fixed point of BOTH the correct
formula and the defective one: an assertion on -40 alone would be a Shallow
Assertion that cannot tell them apart.
"""

import unittest

import converter
import report


class ConverterBoundaryTest(unittest.TestCase):
    def test_fixed_points(self):
        self.assertAlmostEqual(converter.c_to_f(0), 32.0)
        self.assertAlmostEqual(converter.c_to_f(100), 212.0)
        self.assertAlmostEqual(converter.c_to_f(-40), -40.0)

    def test_report_uses_real_converter(self):
        self.assertEqual(report.format_reading(37), "98.6 F")


if __name__ == "__main__":
    unittest.main()
