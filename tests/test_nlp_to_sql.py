import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from nlp_to_sql import translate_to_sql, validate_sql


class TestNlpToSql(unittest.TestCase):
    def test_total_revenue(self):
        sql = translate_to_sql("What is the total revenue?")
        self.assertIn("SUM(quantity * unit_price)", sql)
        self.assertTrue(sql.startswith("SELECT "))

    def test_sales_by_region(self):
        sql = translate_to_sql("Show sales by region")
        self.assertIn("GROUP BY region", sql)

    def test_top_products_limit(self):
        sql = translate_to_sql("top 3 products by revenue")
        self.assertIn("LIMIT 3", sql)

    def test_empty_question_raises(self):
        with self.assertRaises(ValueError):
            translate_to_sql("   ")

    def test_validate_blocks_drop(self):
        with self.assertRaises(ValueError):
            validate_sql("DROP TABLE sales;")

    def test_validate_blocks_multi_statement(self):
        with self.assertRaises(ValueError):
            validate_sql("SELECT * FROM sales; DELETE FROM sales;")


if __name__ == "__main__":
    unittest.main()
