import unittest
from unittest.mock import Mock

from expense import Expense
from expense_manager import ExpenseManager


class ExpenseManagerTests(unittest.TestCase):
    def setUp(self):
        self.repository = Mock()
        self.repository.load.return_value = []
        self.manager = ExpenseManager(self.repository)

    def test_add_saves_and_returns_expense(self):
        expense = self.manager.add_expense("Lunch", 10, "today")
        self.assertEqual(expense.description, "Lunch")
        self.repository.save.assert_called_once_with([expense])

    def test_list_returns_copy(self):
        listed = self.manager.list_expenses()
        self.assertEqual(listed, [])
        self.assertIsNot(listed, self.manager.expenses)

    def test_total_spending(self):
        self.manager.expenses = [Expense("A", 1.1, "today"), Expense("B", 2.2, "today")]
        self.assertEqual(self.manager.total_spending(), 3.3)

    def test_empty_total(self): self.assertEqual(self.manager.total_spending(), 0)

    def test_invalid_expense_is_not_saved(self):
        with self.assertRaises(ValueError): self.manager.add_expense("", 1, "today")
        self.repository.save.assert_not_called()
