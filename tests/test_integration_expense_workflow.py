import tempfile
import unittest
from pathlib import Path

from expense_manager import ExpenseManager
from expense_repository import ExpenseRepository


class ExpenseWorkflowIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "nested" / "expenses.json"
        self.manager = ExpenseManager(ExpenseRepository(self.path))

    def tearDown(self): self.temp.cleanup()

    def test_add_persists_expense_and_reload_reads_it(self):
        self.manager.add_expense("Coffee", 3.5, "2026-12-01")
        reloaded = ExpenseManager(ExpenseRepository(self.path))
        self.assertEqual(reloaded.list_expenses()[0].description, "Coffee")

    def test_multiple_expenses_total_after_reload(self):
        self.manager.add_expense("Coffee", 3.5, "2026-12-01")
        self.manager.add_expense("Lunch", 10, "2026-12-01")
        self.assertEqual(ExpenseManager(ExpenseRepository(self.path)).total_spending(), 13.5)

    def test_list_contains_expense_objects(self):
        self.manager.add_expense("Bus", 2, "2026-12-02")
        self.assertEqual(self.manager.list_expenses()[0].date, "2026-12-02")

    def test_bad_input_does_not_create_or_change_data(self):
        with self.assertRaises(ValueError): self.manager.add_expense("", 2, "2026-12-08")
        self.assertEqual(self.path.exists(), False)

    def test_empty_file_loads_as_empty_tracker(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("", encoding="utf-8")
        self.assertEqual(ExpenseManager(ExpenseRepository(self.path)).list_expenses(), [])

    def test_corrupt_file_fails_to_start_manager(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("not json", encoding="utf-8")
        with self.assertRaises(ValueError): ExpenseManager(ExpenseRepository(self.path))

    def test_remove_expense_updates_saved_file(self):
        self.manager.add_expense("Coffee", 3.5, "2026-12-01")
        self.manager.add_expense("Lunch", 10, "2026-12-01")
        self.manager.remove_expense(1)
        reloaded = ExpenseManager(ExpenseRepository(self.path))
        self.assertEqual(len(reloaded.list_expenses()), 1)
        self.assertEqual(reloaded.list_expenses()[0].description, "Lunch")

    def test_remove_bad_number_leaves_file_unchanged(self):
        self.manager.add_expense("Coffee", 3.5, "2026-12-01")
        with self.assertRaises(ValueError):
            self.manager.remove_expense(2)
        self.assertEqual(len(ExpenseManager(ExpenseRepository(self.path)).list_expenses()), 1)
