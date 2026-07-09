from expense_tracker.services import add_expense, calculate_total
from expense_tracker.storage import load_expenses, save_expenses


def show_menu() -> None:
    print("\nExpense Tracker CLI")
    print("1. Add expense")
    print("2. List expenses")
    print("3. Show total spending")
    print("4. Quit")


def handle_add_expense() -> None:
    expenses = load_expenses()

    category = input("Category: ")
    amount_text = input("Amount: ")
    description = input("Description: ")

    try:
        amount = float(amount_text)
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    new_expense = add_expense(
        expenses=expenses,
        category=category,
        amount=amount,
        description=description,
    )

    save_expenses(expenses)
    print(f"Saved expense: {new_expense.description} (${new_expense.amount:.2f})")


def handle_list_expenses() -> None:
    expenses = load_expenses()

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
            handle_total_spending()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
