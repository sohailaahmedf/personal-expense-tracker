
import json
from datetime import date

# Load existing expenses from the JSON file
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)

except FileNotFoundError:
    expenses = []


# Save expenses to the JSON file
def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():

    categories = [
        "Food",
        "Transport",
        "Shopping",
        "Entertainment",
        "Bills",
        "Other"
    ]

    print("\n--- Add New Expense ---")

    while True:
        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    description = input("Enter expense description: ")

    print("\nAvailable categories:")

    for category in categories:
        print("-", category)

    while True:
        category = input("Enter category: ").capitalize()

        if category in categories:
            break

        print("Invalid category. Please choose from the list.")

    expense = {
        "amount": amount,
        "description": description,
        "category": category,
        "date": str(date.today())
    }

    expenses.append(expense)

    save_expenses()

    print("Expense added successfully!")


# View all expenses
def view_expenses():

    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:

        print("Description:", expense["description"])
        print("Amount:", expense["amount"])
        print("Category:", expense.get("category", "Not specified"))
        print("Date:", expense.get("date", "Not specified"))
        print("--------------------")


# Calculate total expenses
def calculate_total():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal expenses:", total)


# Calculate spending by category
def category_summary():

    category_totals = {}

    for expense in expenses:

        category = expense.get("category", "Other")
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount

        else:
            category_totals[category] = amount

    print("\n--- Spending by Category ---")

    if not category_totals:
        print("No expenses found.")
        return

    for category, total in category_totals.items():
        print(category, ":", total)


# Main program menu
while True:

    print("\n===== Personal Expense Tracker =====")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Calculate total")
    print("4. Category summary")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        calculate_total()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Thank you for using the Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
