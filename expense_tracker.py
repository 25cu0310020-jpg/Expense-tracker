import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_expenses(expenses):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    description = input("Description: ").strip()
    category = input("Category: ").strip() or "Other"

    try:
        amount = float(input("Amount: ").strip())
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Invalid amount.")
        return

    expenses.append({
        "description": description,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d"),
    })
    save_expenses(expenses)
    print("Expense added.")


def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nExpenses:")
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['date']} | {expense['category']} | "
            f"{expense['description']} | ₹{expense['amount']:.2f}"
        )


def delete_expense(expenses):
    list_expenses(expenses)
    if not expenses:
        return

    try:
        index = int(input("Expense number to delete: ").strip())
        deleted = expenses.pop(index - 1)
    except (ValueError, IndexError):
        print("Invalid expense number.")
        return

    save_expenses(expenses)
    print(f"Deleted: {deleted['description']}")


def show_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenses: ₹{total:.2f}")


def show_category_totals(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    if not totals:
        print("No expenses recorded.")
        return

    print("\nExpenses by category:")
    for category, amount in sorted(totals.items()):
        print(f"{category}: ₹{amount:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\nExpense Tracker")
        print("1. Add expense")
        print("2. List expenses")
        print("3. Delete expense")
        print("4. Show total")
        print("5. Show category totals")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            show_total(expenses)
        elif choice == "5":
            show_category_totals(expenses)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
