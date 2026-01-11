import csv
import datetime
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

def load_expenses():
    """Load expenses from CSV file if it exists."""
    expenses = []
    try:
        with open(FILE_NAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    expenses.append({
                        "date": row["date"],
                        "category": row["category"],
                        "amount": float(row["amount"])
                    })
                except ValueError:
                    
                    continue
    except FileNotFoundError:
        pass
    return expenses

def save_expenses(expenses):
    """Save expenses to CSV file."""
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    """Add a new expense with validation."""
    try:
        amount = float(input("💵 Enter amount: ").strip())
        if amount <= 0:
            print("❌ Amount must be positive.")
            return
        category = input("📂 Enter category (Food/Transport/Entertainment/etc): ").strip().title()
        date = input("📅 Enter date (YYYY-MM-DD) or leave blank for today: ").strip()
        if not date:
            date = datetime.date.today().isoformat()
        else:
            try:
                datetime.datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                print("❌ Invalid date format. Use YYYY-MM-DD.")
                return
        expenses.append({"date": date, "category": category, "amount": amount})
        print("✅ Expense added successfully!")
    except ValueError:
        print("❌ Invalid input. Amount must be a number.")

def view_expenses(expenses):
    """Display all expenses."""
    if not expenses:
        print("📭 No expenses recorded yet.")
        return
    print("\nDate        | Category     | Amount")
    print("-" * 35)
    for exp in expenses:
        print(f"{exp['date']} | {exp['category']:<12} | ${exp['amount']:.2f}")

def generate_report(expenses):
    """Generate total and category-wise report with visualization."""
    if not expenses:
        print("📭 No expenses to report.")
        return

    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total Spending: ${total:.2f}")

    category_totals = {}
    for exp in expenses:
        category_totals[exp["category"]] = category_totals.get(exp["category"], 0) + exp["amount"]

    print("\n📊 Spending by Category:")
    for cat, amt in category_totals.items():
        print(f"{cat}: ${amt:.2f}")

    
    plt.figure(figsize=(6,4))
    plt.bar(category_totals.keys(), category_totals.values(), color="skyblue")
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount ($)")
    plt.tight_layout()
    plt.show(block=False)

    plt.figure(figsize=(6,6))
    plt.pie(category_totals.values(), labels=category_totals.keys(), autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show(block=False)

def highest_expense(expenses):
    """Find the highest expense recorded."""
    if not expenses:
        print("📭 No expenses recorded.")
        return
    max_exp = max(expenses, key=lambda x: x["amount"])
    print(f"\n🔎 Highest Expense: {max_exp['category']} - ${max_exp['amount']:.2f} on {max_exp['date']}")

def main():
    expenses = load_expenses()
    while True:
        print("\n--- Personal Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Generate Report")
        print("4. Highest Expense")
        print("5. Save and Exit")
        choice = input("👉 Enter choice (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            generate_report(expenses)
        elif choice == "4":
            highest_expense(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("✅ Expenses saved. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()