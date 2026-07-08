from datetime import date

from expense_tracker.models import Expense
from expense_tracker.storage import load_expenses, save_expenses


def main() -> None:
    expenses = load_expenses()

    new_expense = Expense(
        id=len(expenses) + 1,
        category="Food",
        amount=18.75,
        description="Chipotle",
        expense_date=date.today().isoformat(),
    )

    expenses.append(new_expense)
    save_expenses(expenses)

    print(f"Saved expense: {new_expense.description}")
    print(f"Total expenses: {len(expenses)}")


if __name__ == "__main__":
    main()
