from expense_tracker.models import Expense
from expense_tracker.storage import load_expenses, save_expenses


def test_save_and_load_expenses(tmp_path) -> None:
    file_path = tmp_path / "expenses.json"

    expenses = [
        Expense(
            id=1,
            category="Food",
            amount=18.75,
            description="Chipotle",
            expense_date="2026-06-18",
        )
    ]

    save_expenses(expenses, file_path)
    loaded_expenses = load_expenses(file_path)

    assert loaded_expenses == expenses
