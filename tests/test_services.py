from expense_tracker.models import Expense
from expense_tracker.services import add_expense, calculate_total, get_next_id


def test_get_next_id_empty_list() -> None:
    assert get_next_id([]) == 1


def test_get_next_id_existing_expenses() -> None:
    expenses = [
        Expense(
            id=1,
            category="Food",
            amount=18.75,
            description="Chipotle",
            expense_date="2026-06-18",
        ),
        Expense(
            id=2,
            category="Gas",
            amount=42.31,
            description="Shell",
            expense_date="2026-06-18",
        ),
    ]

    assert get_next_id(expenses) == 3


def test_add_expense() -> None:
    expenses = []

    new_expense = add_expense(
        expenses=expenses,
        category="Food",
        amount=18.75,
        description="Chipotle",
    )

    assert new_expense.id == 1
    assert new_expense.category == "Food"
    assert new_expense.amount == 18.75
    assert new_expense.description == "Chipotle"
    assert len(expenses) == 1


def test_calculate_total() -> None:
    expenses = [
        Expense(
            id=1,
            category="Food",
            amount=18.75,
            description="Chipotle",
            expense_date="2026-06-18",
        ),
        Expense(
            id=2,
            category="Gas",
            amount=42.31,
            description="Shell",
            expense_date="2026-06-18",
        ),
    ]

    assert calculate_total(expenses) == 61.06
