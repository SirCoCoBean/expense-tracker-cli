from datetime import date

from expense_tracker.models import Expense


### Our App Logic base
def get_next_id(expenses: list[Expense]) -> int:
    if not expenses:
        return 1

    return max(expense.id for expense in expenses) + 1


def add_expense(
    expenses: list[Expense],
    category: str,
    amount: float,
    description: str,
) -> Expense:
    new_expense = Expense(
        id=get_next_id(expenses),
        category=category,
        amount=amount,
        description=description,
        expense_date=date.today().isoformat(),
    )

    expenses.append(new_expense)
    return new_expense


def calculate_total(expenses: list[Expense]) -> float:
    return sum(expense.amount for expense in expenses)
