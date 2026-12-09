# JSON file storage for expenses.

import json
from pathlib import Path

from expense import Expense


class ExpenseRepository:
    def __init__(self, path=None):
        self.path = Path(path) if path is not None else Path.home() / ".expense_tracker.json"

    def load(self):
        if not self.path.exists() or self.path.stat().st_size == 0:
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError("Expense data file contains invalid JSON.") from exc
        if not isinstance(data, list):
            raise ValueError("Expense data must be a list.")
        try:
            expenses = []
            for item in data:
                expenses.append(Expense.from_dict(item))
            return expenses
        except (KeyError, TypeError) as exc:
            raise ValueError("Expense data file contains an invalid record.") from exc

    def save(self, expenses):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        data = []
        for expense in expenses:
            data.append(expense.to_dict())
        self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")
