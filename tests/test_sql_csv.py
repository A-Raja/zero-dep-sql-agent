import csv
import tempfile
import unittest
from pathlib import Path
from grok_sql_testgen import write_sql_tests_csv


class TestSqlCsvWriter(unittest.TestCase):
    def test_write_sql_tests_csv(self):
        rows = [
            {"test_id": "TC001", "description": "Count orders", "sql": "SELECT COUNT(*) FROM orders;"},
            {"test_id": "TC002", "description": "Null check", "sql": "SELECT COUNT(*) FROM orders WHERE id IS NULL;"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out = write_sql_tests_csv(rows, Path(tmp) / "queries.csv")
            with open(out, newline="", encoding="utf-8") as f:
                parsed = list(csv.DictReader(f))
        self.assertEqual(len(parsed), 2)
        self.assertEqual(parsed[0]["test_id"], "TC001")
        self.assertEqual(parsed[1]["sql"], "SELECT COUNT(*) FROM orders WHERE id IS NULL;")


if __name__ == "__main__":
    unittest.main()
