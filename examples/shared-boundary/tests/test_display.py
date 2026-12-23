import unittest

from display import show_price


class DisplayTest(unittest.TestCase):
    def test_price_label(self):
        self.assertEqual(show_price("12.50"), "$12.50")
        self.assertEqual(show_price("$1,012.05"), "$1012.05")


if __name__ == "__main__":
    unittest.main()
