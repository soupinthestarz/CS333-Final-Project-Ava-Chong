import json
import tempfile
import unittest
from pathlib import Path

from expense import Expense
from expense_repository import ExpenseRepository


class ExpenseRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "expenses.json"
        self.repository = ExpenseRepository(self.path)

    def tearDown(self): self.temp.cleanup()

    def test_missing_file_returns_empty_list(self): self.assertEqual(self.repository.load(), [])

    def test_save_creates_parent_and_file(self):
        self.repository.save([Expense("Tea", 2, "2026-12-08")])
        self.assertTrue(self.path.exists())

    def test_saved_records_load_as_expenses(self):
        self.repository.save([Expense("Tea", 2, "2026-12-08")])
        self.assertEqual(self.repository.load()[0].description, "Tea")

    def test_malformed_json_raises_value_error(self):
        self.path.write_text("{", encoding="utf-8")
        with self.assertRaises(ValueError): self.repository.load()

    def test_non_list_json_raises_value_error(self):
        self.path.write_text(json.dumps({"expense": 1}), encoding="utf-8")
        with self.assertRaises(ValueError): self.repository.load()

    def test_invalid_record_raises_value_error(self):
        self.path.write_text(json.dumps([{"amount": 1}]), encoding="utf-8")
        with self.assertRaises(ValueError): self.repository.load()
