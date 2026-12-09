# Expense record and its validation rules.


from datetime import date as Date


class Expense:
    def __init__(self, description, amount, date):
        description = str(description).strip()
        date = str(date).strip()
        if not description:
            raise ValueError("Description cannot be empty.")
        try:
            amount = float(amount)
        except (TypeError, ValueError) as exc:
            raise ValueError("Amount must be a number.") from exc
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if not date:
            raise ValueError("Date cannot be empty.")
        try:
            parsed_date = Date.fromisoformat(date)
        except ValueError as exc:
            raise ValueError("Date must be a valid date in YYYY-MM-DD format.") from exc
        if parsed_date.isoformat() != date:
            raise ValueError("Date must be in YYYY-MM-DD format.")
        self.description = description
        self.amount = round(amount, 2)
        self.date = date

    def to_dict(self):
        info = {}
        info["description"] = self.description
        info["amount"] = self.amount
        info["date"] = self.date
        return info

    @classmethod
    def from_dict(cls, data):
        return cls(data["description"], data["amount"], data["date"])
