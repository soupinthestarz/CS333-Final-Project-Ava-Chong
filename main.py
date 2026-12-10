# Command-line entry point for the Personal Expense Tracker.
# This program will automatically download executable after tests pass via github runner. Will be enabled for demo, then disabled for security purposes.

from expense_manager import ExpenseManager
from expense_repository import ExpenseRepository


def main():
    try:
        manager = ExpenseManager(ExpenseRepository())
    except (ValueError, OSError) as exc:
        print(f"Could not load expenses: {exc}")
        return
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Remove expense")
        print("4. Show total")
        print("5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            try:
                expense = manager.add_expense(input("Description: "), input("Amount: "), input("Date (YYYY-MM-DD): "))
                print(f"Added {expense.description}.")
            except (ValueError, OSError) as exc:
                print(f"Could not add expense: {exc}")
        elif choice == "2":
            expenses = manager.list_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            for number, expense in enumerate(expenses, start=1):
                print(f"{number}. {expense.date} | {expense.description} | ${expense.amount:.2f}")
        elif choice == "3":
            try:
                number = int(input("Enter the expense number to remove: "))
                removed = manager.remove_expense(number)
                print(f"Removed {removed.description}.")
            except (ValueError, OSError) as exc:
                print(f"Could not remove expense: {exc}")
        elif choice == "4":
            print(f"Total spending: ${manager.total_spending():.2f}")
        elif choice == "5":
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
