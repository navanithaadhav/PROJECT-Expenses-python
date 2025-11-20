# Daily Expense Tracker

# List to store all expenses
expenses = []

# Function to add expense
def add_expense():
    category = input("Enter category (Food, Travel, Bills, etc.): ").capitalize()
    amount = float(input("Enter amount: "))
    note = input("Enter note (optional): ")

    expense = {
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(expense)
    print(f"✅ Expense added successfully: {category} - ₹{amount:.2f}")

# Function to calculate total spent
def total_spent():
    total = sum(item["amount"] for item in expenses)
    print(f"\n💰 Total amount spent: ₹{total:.2f}")

# Function to find highest expense
def highest_expense():
    if not expenses:
        print("\nNo expenses yet!")
        return

    highest = max(expenses, key=lambda x: x["amount"])
    print("\n💸 Highest Expense:")
    print(f"Category: {highest['category']}")
    print(f"Amount: ₹{highest['amount']:.2f}")
    print(f"Note: {highest['note']}")

# Function to view expenses by category
def view_by_category():
    if not expenses:
        print("\nNo expenses yet!")
        return

    category = input("Enter category to view: ").capitalize()
    filtered = [e for e in expenses if e["category"] == category]

    if not filtered:
        print(f"\nNo expenses found under category '{category}'.")
        return

    print(f"\n📂 Expenses in category: {category}")
    print("-" * 40)
    total = 0
    for e in filtered:
        print(f"{e['category']:<15} ₹{e['amount']:>8.2f}  |  {e['note']}")
        total += e["amount"]

    print("-" * 40)
    print(f"Total for {category}: ₹{total:.2f}")

# Function to show all expenses
def show_all_expenses():
    if not expenses:
        print("\nNo expenses to show!")
        return

    print("\n🧾 All Expenses")
    print("-" * 45)
    for e in expenses:
        print(f"{e['category']:<15} ₹{e['amount']:>8.2f}  |  {e['note']}")
    print("-" * 45)

# Main menu loop
while True:
    print("\n==============================")
    print("💼 DAILY EXPENSE TRACKER MENU")
    print("==============================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Expenses by Category")
    print("4. Show Total Spent")
    print("5. Show Highest Expense")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_all_expenses()
    elif choice == "3":
        view_by_category()
    elif choice == "4":
        total_spent()
    elif choice == "5":
        highest_expense()
    elif choice == "6":
        print("\n👋 Thank you for using Expense Tracker!")
        break
    else:
        print("❌ Invalid choice! Please try again.")
