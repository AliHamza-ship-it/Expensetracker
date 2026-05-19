import json
import os

FILE_NAME = "expenses.json"

# Load expenses from file
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Add expense
def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food, Travel, Bills, etc.): ")
        
        expense = {
            "amount": amount,
            "category": category
        }
        
        expenses.append(expense)
        save_expenses(expenses)
        print("✅ Expense added & saved!\n")
    
    except ValueError:
        print("❌ Invalid amount. Try again.\n")

# View expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.\n")
        return
    
    print("\n📋 All Expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. Amount: {exp['amount']} | Category: {exp['category']}")
    print()

# Total expense
def total_expense(expenses):
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total Expense: {total}\n")

# Category summary
def category_summary(expenses):
    summary = {}
    
    for exp in expenses:
        category = exp["category"]
        summary[category] = summary.get(category, 0) + exp["amount"]
    
    print("\n📊 Category-wise Summary:")
    for cat, amt in summary.items():
        print(f"{cat}: {amt}")
    print()

# Main menu
def main():
    expenses = load_expenses()  # Load saved data
    
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expense(expenses)
        elif choice == "4":
            category_summary(expenses)
        elif choice == "5":
            print("Exiting... 👋")
            break
        else:
            print("❌ Invalid choice, try again.\n")

# Run program
main()