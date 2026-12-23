"""The test under review: green, but the converter is replaced by a double."""

import unittest
from unittest import mock

import report


class FormatReadingTest(unittest.TestCase):
    @mock.patch("converter.c_to_f", return_value=212.0)
    def test_formats_boiling_point(self, fake_convert):
        self.assertEqual(report.format_reading(100), "212.0 F")
        fake_convert.assert_called_once_with(100)


if __name__ == "__main__":
    unittest.main()
