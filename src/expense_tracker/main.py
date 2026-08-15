from expense_tracker.models import Expense
from expense_tracker.services import (
    add_expense,
    calculate_total,
    delete_expense,
    search_by_category,
)
from expense_tracker.storage import load_expenses, save_expenses


def show_menu() -> None:
    print("\nExpense Tracker CLI")
    print("1. Add expense")
    print("2. List expenses")
    print("3. Search expenses by category")
    print("4. Delete expense")
    print("5. Show total spending")
    print("6. Quit")


def display_expenses(expenses: list[Expense]) -> None:
    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print(
            f"{expense.id}. {expense.category} | "
            f"${expense.amount:.2f} | "
            f"{expense.description} | "
            f"{expense.expense_date}"
        )


def handle_add_expense() -> None:
    expenses = load_expenses()

    category = input("Category: ")
    amount_text = input("Amount: ")
    description = input("Description: ")

    try:
        amount = float(amount_text)

        new_expense = add_expense(
            expenses=expenses,
            category=category,
            amount=amount,
            description=description,
        )

    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    save_expenses(expenses)

    print(f"Saved expense: {new_expense.description} (${new_expense.amount:.2f})")


def handle_list_expenses() -> None:
    expenses = load_expenses()
    display_expenses(expenses)


def handle_search_expenses() -> None:
    expenses = load_expenses()

    category = input("Enter category to search: ")

    results = search_by_category(expenses, category)

    display_expenses(results)


def handle_delete_expense() -> None:
    expenses = load_expenses()

    expense_id_text = input("Enter expense ID to delete: ")

    try:
        expense_id = int(expense_id_text)

    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    was_deleted = delete_expense(expenses, expense_id)

    if was_deleted:
        save_expenses(expenses)
        print(f"Deleted expense with ID {expense_id}.")

    else:
        print(f"No expense found with ID {expense_id}.")


def handle_total_spending() -> None:
    expenses = load_expenses()

    total = calculate_total(expenses)

    print(f"Total spending: ${total:.2f}")


def main() -> None:
    while True:
        show_menu()

        choice = input("Choose an option: ")

        if choice == "1":
            handle_add_expense()

        elif choice == "2":
            handle_list_expenses()

        elif choice == "3":
            handle_search_expenses()

        elif choice == "4":
            handle_delete_expense()

        elif choice == "5":
            handle_total_spending()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, 4, 5, or 6.")


if __name__ == "__main__":
    main()
