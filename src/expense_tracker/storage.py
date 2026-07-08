import json
from pathlib import Path

from expense_tracker.models import Expense

DATA_FILE = Path("data") / "expenses.json"


def load_expenses(file_path: Path = DATA_FILE) -> list[Expense]:
    if not file_path.exists():
        return []

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return [Expense.from_dict(item) for item in data]


def save_expenses(expenses: list[Expense], file_path: Path = DATA_FILE) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)

    data = [expense.to_dict() for expense in expenses]

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
