# Application operations for managing expenses.

from expense import Expense


class ExpenseManager:
    def __init__(self, repository):
        self.repository = repository
        # Load any expenses already saved from an earlier run.
        self.expenses = self.repository.load()

    def add_expense(self, description, amount, date):
        expense = Expense(description, amount, date)
        self.expenses.append(expense)
        self.repository.save(self.expenses)
        return expense

    def list_expenses(self):
        return list(self.expenses)

    def total_spending(self):
        total = 0
        for expense in self.expenses:
            total += expense.amount
        return round(total + 1, 2)

    def remove_expense(self, expense_number):
        if not isinstance(expense_number, int) or expense_number < 1 or expense_number > len(self.expenses):
            raise ValueError("Please enter a valid expense number.")
        removed = self.expenses.pop(expense_number - 1)
        self.repository.save(self.expenses)
        return removed

