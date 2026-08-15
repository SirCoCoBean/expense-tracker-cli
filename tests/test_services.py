import pytest

from expense_tracker.models import Expense
from expense_tracker.services import (
    add_expense,
    calculate_total,
    delete_expense,
    get_next_id,
    search_by_category,
)


def test_get_next_id_empty_list() -> None:
    assert get_next_id([]) == 1


def test_get_next_id_existing_expenses() -> None:
    expenses = [
        Expense(1, "Food", 18.75, "Chipotle", "2026-06-18"),
        Expense(2, "Gas", 42.31, "Shell", "2026-06-18"),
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


def test_add_expense_rejects_negative_amount() -> None:
    with pytest.raises(ValueError):
        add_expense([], "Food", -10.00, "Bad expense")


def test_add_expense_rejects_empty_category() -> None:
    with pytest.raises(ValueError):
        add_expense([], "", 10.00, "No category")


def test_calculate_total() -> None:
    expenses = [
        Expense(1, "Food", 18.75, "Chipotle", "2026-06-18"),
        Expense(2, "Gas", 42.31, "Shell", "2026-06-18"),
    ]

    assert calculate_total(expenses) == 61.06


def test_search_by_category() -> None:
    expenses = [
        Expense(1, "Food", 18.75, "Chipotle", "2026-06-18"),
        Expense(2, "Gas", 42.31, "Shell", "2026-06-18"),
        Expense(3, "Food", 12.50, "Burger", "2026-06-18"),
    ]

    results = search_by_category(expenses, "food")

    assert len(results) == 2
    assert results[0].description == "Chipotle"
    assert results[1].description == "Burger"


def test_delete_expense_success() -> None:
    expenses = [
        Expense(1, "Food", 18.75, "Chipotle", "2026-06-18"),
        Expense(2, "Gas", 42.31, "Shell", "2026-06-18"),
    ]

    was_deleted = delete_expense(expenses, 1)

    assert was_deleted is True
    assert len(expenses) == 1
    assert expenses[0].id == 2


def test_delete_expense_not_found() -> None:
    expenses = [
        Expense(1, "Food", 18.75, "Chipotle", "2026-06-18"),
    ]

    was_deleted = delete_expense(expenses, 99)

    assert was_deleted is False
    assert len(expenses) == 1
