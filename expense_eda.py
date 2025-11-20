import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# DataFrame to store expenses
df = pd.DataFrame(columns=["category", "amount", "note"])

# Function to add expense
def add_expense():
    global df
    category = input("Enter category (Food, Travel, Bills, etc.): ").capitalize()
    amount = float(input("Enter amount: "))
    note = input("Enter note: ")

    new_expense = pd.DataFrame({"category": [category], "amount": [amount], "note": [note]})
    df = pd.concat([df, new_expense], ignore_index=True)

    print(f"✅ Expense added: {category} - ₹{amount:.2f}")

# Function to view all expenses
def show_all_expenses():
    if df.empty:
        print("\nNo expenses recorded!")
        return
    print("\n🧾 All Expenses")
    print(df)

# Total amount spent (NumPy)
def total_spent():
    if df.empty:
        print("\nNo expenses!")
        return
    total = np.sum(df["amount"])
    print(f"\n💰 Total Spent: ₹{total:.2f}")

# Highest expense
def highest_expense():
    if df.empty:
        print("\nNo expenses!")
        return
    highest = df.loc[df["amount"].idxmax()]
    print("\n💸 Highest Expense")
    print(highest)

# View expenses by category
def view_by_category():
    if df.empty:
        print("\nNo expenses!")
        return
    category = input("Enter category: ").capitalize()
    filtered = df[df["category"] == category]

    if filtered.empty:
        print("\nNo expenses found under this category.")
        return

    print(filtered)

# 📊 EDA - Category-wise spending bar chart
def plot_category_spending():
    if df.empty:
        print("\nNo data to plot!")
        return
    totals = df.groupby("category")["amount"].sum()

    plt.figure(figsize=(7,5))
    totals.plot(kind="bar")
    plt.title("Category-wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Total Amount (₹)")
    plt.show()

# 📊 EDA - Pie chart of expenses
def plot_expense_pie():
    if df.empty:
        print("\nNo data to plot!")
        return
    totals = df.groupby("category")["amount"].sum()

    plt.figure(figsize=(6,6))
    totals.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.ylabel("")
    plt.show()

# Main Menu
while True:
    print("\n============================")
    print("💼 DAILY EXPENSE TRACKER")
    print("============================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Expenses by Category")
    print("4. Show Total Spent")
    print("5. Show Highest Expense")
    print("6. Plot Category Spending (Bar Chart)")
    print("7. Plot Expense Distribution (Pie Chart)")
    print("8. Exit")

    choice = input("Enter choice (1-8): ")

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
        plot_category_spending()
    elif choice == "7":
        plot_expense_pie()
    elif choice == "8":
        print("\n👋 Exiting...")
        break
    else:
        print("❌ Invalid Choice")
