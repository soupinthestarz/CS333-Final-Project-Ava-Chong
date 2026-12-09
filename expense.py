# Expense record and its validation rules.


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
