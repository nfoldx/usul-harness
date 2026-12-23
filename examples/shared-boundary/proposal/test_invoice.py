import unittest
from decimal import Decimal

from invoice import invoice_total


class InvoiceTest(unittest.TestCase):
    def test_total_in_cents(self):
        self.assertEqual(invoice_total(["1.50", "$2.25"]), Decimal("3.75"))


if __name__ == "__main__":
    unittest.main()
