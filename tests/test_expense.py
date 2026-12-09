import unittest

from expense import Expense


class ExpenseTests(unittest.TestCase):
    def test_fields_are_normalized(self):
        expense = Expense(" Lunch ", "12.345", " 2026-12-01 ")
        self.assertEqual(expense.to_dict(), {"description": "Lunch", "amount": 12.35, "date": "2026-12-01"})

    def test_empty_description_rejected(self):
        with self.assertRaises(ValueError): Expense(" ", 2, "2026-12-08")

    def test_invalid_amount_rejected(self):
        with self.assertRaises(ValueError): Expense("Bus", "abc", "2026-12-08")

    def test_nonpositive_amount_rejected(self):
        with self.assertRaises(ValueError): Expense("Bus", 0, "2026-12-08")

    def test_empty_date_rejected(self):
        with self.assertRaises(ValueError): Expense("Bus", 1, " ")

    def test_from_dict(self):
        self.assertEqual(Expense.from_dict({"description":"Bus", "amount":2, "date":"2026-12-08"}).amount, 2)
