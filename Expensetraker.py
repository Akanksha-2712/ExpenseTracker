import os

FILE = "expenses.txt"

# -------------------------
# Function to add expense
# -------------------------
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    amount = input("Enter amount: ")
    note = input("Enter note: ")

    record = f"{date} | {category} | {amount} | {note}\n"

    with open(FILE, "a") as f:
        f.write(record)

    print("\nExpense added successfully!\n")


# -------------------------
# Function to view expenses
# -------------------------
def view_expenses():
    if not os.path.exists(FILE):
        print("No expenses recorded yet.\n")
        return

    print("\n------ All Expenses ------")
    with open(FILE, "r") as f:
        data = f.readlines()

    for line in data:
        print(line.strip())
    print("--------------------------\n")


# -------------------------
# Function to search expenses
# -------------------------
def search_expense():
    keyword = input("Enter category or date to search: ").lower()

    if not os.path.exists(FILE):
        print("No expense file found.\n")
        return

    print("\n----- Search Results -----")
    found = False
    with open(FILE, "r") as f:
        for line in f:
            if keyword in line.lower():
                print(line.strip())
                found = True

    if not found:
        print("No matching expenses found.")
    print("--------------------------\n")


# -------------------------
# Function to calculate monthly total
# -------------------------
def monthly_total():
    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")

    total = 0
    found = False

    if not os.path.exists(FILE):
        print("No expenses recorded.\n")
        return

    with open(FILE, "r") as f:
        for line in f:
            parts = line.split("|")
            date = parts[0].strip()
            amount = float(parts[2].strip())

            d_year, d_month, _ = date.split("-")

            if d_year == year and d_month == month:
                total += amount
                found = True

    if found:
        print(f"\nTotal expenses for {month}-{year}: ₹{total}\n")
    else:
        print("No records found for this month.\n")


# -------------------------
# Delete an expense (Optional)
# -------------------------
def delete_expense():
    view_expenses()
    delete_line = input("Enter the exact record to delete: ")

    if not os.path.exists(FILE):
        print("No expense file found.\n")
        return

    with open(FILE, "r") as f:
        lines = f.readlines()

    with open(FILE, "w") as f:
        for line in lines:
            if delete_line not in line:
                f.write(line)

    print("\nRecord deleted (if it existed).\n")


# -------------------------
# MAIN MENU
# -------------------------
while True:
    print("====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Monthly Total")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        search_expense()
    elif choice == "4":
        monthly_total()
    elif choice == "5":
        delete_expense()
    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.\n")