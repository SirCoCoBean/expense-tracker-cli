from datetime import date

from expense_tracker.models import Expense


def get_next_id(expenses: list[Expense]) -> int:
    if not expenses:
        return 1

    return max(expense.id for expense in expenses) + 1


def validate_amount(amount: float) -> None:
    if amount <= 0:
        raise ValueError("Amount must be greater than 0.")


def add_expense(
    expenses: list[Expense],
    category: str,
    amount: float,
    description: str,
) -> Expense:
    validate_amount(amount)

    if not category.strip():
        raise ValueError("Category cannot be empty.")

    new_expense = Expense(
        id=get_next_id(expenses),
        category=category.strip(),
        amount=amount,
        description=description.strip(),
        expense_date=date.today().isoformat(),
    )

    expenses.append(new_expense)
    return new_expense


def calculate_total(expenses: list[Expense]) -> float:
    return sum(expense.amount for expense in expenses)


def search_by_category(expenses: list[Expense], category: str) -> list[Expense]:
    normalized_category = category.strip().lower()

    return [
        expense
        for expense in expenses
        if expense.category.lower() == normalized_category
    ]


def delete_expense(expenses: list[Expense], expense_id: int) -> bool:
    for expense in expenses:
        if expense.id == expense_id:
            expenses.remove(expense)
            return True

    return False
