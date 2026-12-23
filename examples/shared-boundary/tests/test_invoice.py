import unittest

from invoice import invoice_total


class InvoiceTest(unittest.TestCase):
    def test_total_in_cents(self):
        self.assertEqual(invoice_total(["1.50", "$2.25"]), 375)


if __name__ == "__main__":
    unittest.main()
