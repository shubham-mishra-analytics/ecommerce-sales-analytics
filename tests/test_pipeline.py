import csv
import sys
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from clean_data import clean_text, parse_date


class TestSalesPipeline(unittest.TestCase):
    def test_parse_date_formats(self):
        self.assertEqual(parse_date("2025-01-15"), "2025-01-15")
        self.assertEqual(parse_date("15-01-2025"), "2025-01-15")
        self.assertEqual(parse_date("2025/01/15"), "2025-01-15")
        self.assertEqual(parse_date("invalid"), "")

    def test_clean_text(self):
        self.assertEqual(clean_text("  mumbai  "), "Mumbai")
        self.assertEqual(clean_text("ELECTRONICS"), "Electronics")

    def test_cleaned_orders_data_quality(self):
        orders_file = BASE_DIR / "data" / "cleaned" / "orders_clean.csv"
        self.assertTrue(orders_file.exists(), "orders_clean.csv should exist")

        with open(orders_file, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

        self.assertGreater(len(rows), 0)

        seen_ids = set()
        for row in rows:
            oid = row["order_id"]
            self.assertNotIn(oid, seen_ids, f"Duplicate order_id found: {oid}")
            seen_ids.add(oid)

            qty = int(row["quantity"])
            self.assertGreater(qty, 0, f"Invalid quantity in {oid}")
            self.assertTrue(row["city"].strip(), f"Blank city in {oid}")
            self.assertTrue(row["customer_name"].strip(), f"Blank customer_name in {oid}")

            expected_rev = round(qty * float(row["unit_price"]), 2)
            self.assertEqual(float(row["total_revenue"]), expected_rev)


if __name__ == "__main__":
    unittest.main()