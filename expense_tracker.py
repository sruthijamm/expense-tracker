import json
import csv
from datetime import datetime


def add_expense(expenses):
    print("\n--- Add New Expense ---")
    
    try:
        amount = float(input("Enter amount: $"))
        
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
        
        category = input("Enter category (e.g., food, transport, entertainment): ").strip()
        description = input("Enter description: ").strip()
        date = input("Enter date (YYYY-MM-DD): ").strip()
        
        if not category or not description or not date:
            print("All fields are required!")
            return
        
        try:
            datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD")
            return
        
        expense = {
            'id': len(expenses) + 1 if expenses else 1,
            'amount': amount,
            'category': category,
            'description': description,
            'date': date
        }
        
        expenses.append(expense)
        print(f"\n✓ Expense added successfully! (ID: {expense['id']})")
        
        check_budget_warning(expenses)
        
    except ValueError:
        print("Invalid amount! Please enter a valid number.")


def view_expenses(expenses):
    print("\n--- All Expenses ---")
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    for expense in expenses:
        print(f"\nID: {expense['id']}")
        print(f"Amount: ${expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")
        print("-" * 40)


def view_summary(expenses):
    print("\n--- Expense Summary ---")
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    total = sum(expense['amount'] for expense in expenses)
    
    categories = {}
    for expense in expenses:
        cat = expense['category']
        if cat in categories:
            categories[cat] += expense['amount']
        else:
            categories[cat] = expense['amount']
    
    print(f"\nTotal Expenses: ${total:.2f}")
    print(f"Number of Expenses: {len(expenses)}")
    print(f"Average Expense: ${total/len(expenses):.2f}")
    
    print("\n--- Spending by Category ---")
    for category, amount in categories.items():
        percentage = (amount / total) * 100
        print(f"{category.capitalize()}: ${amount:.2f} ({percentage:.1f}%)")


def delete_expense(expenses):
    print("\n--- Delete Expense ---")
    
    if not expenses:
        print("No expenses to delete.")
        return
    
    try:
        expense_id = int(input("Enter the ID of the expense to delete: "))
        
        for expense in expenses:
            if expense['id'] == expense_id:
                expenses.remove(expense)
                print(f"✓ Expense ID {expense_id} deleted successfully!")
                return
        
        print(f"Expense with ID {expense_id} not found.")
        
    except ValueError:
        print("Invalid ID! Please enter a number.")


def view_by_category(expenses):
    print("\n--- View by Category ---")
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    category = input("Enter category to filter: ").strip().lower()
    
    filtered = [exp for exp in expenses if exp['category'].lower() == category]
    
    if not filtered:
        print(f"No expenses found in category '{category}'.")
        return
    
    print(f"\n--- Expenses in '{category}' ---")
    total = sum(exp['amount'] for exp in filtered)
    
    for expense in filtered:
        print(f"\nID: {expense['id']}")
        print(f"Amount: ${expense['amount']:.2f}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")
        print("-" * 40)
    
    print(f"\nTotal in '{category}': ${total:.2f}")


def sort_expenses(expenses):
    print("\n--- Sort Expenses ---")
    
    if not expenses:
        print("No expenses to sort.")
        return
    
    print("1. Sort by Date (oldest first)")
    print("2. Sort by Date (newest first)")
    print("3. Sort by Amount (lowest first)")
    print("4. Sort by Amount (highest first)")
    
    choice = input("\nChoose sorting option: ")
    
    if choice == '1':
        sorted_expenses = sorted(expenses, key=lambda x: x['date'])
    elif choice == '2':
        sorted_expenses = sorted(expenses, key=lambda x: x['date'], reverse=True)
    elif choice == '3':
        sorted_expenses = sorted(expenses, key=lambda x: x['amount'])
    elif choice == '4':
        sorted_expenses = sorted(expenses, key=lambda x: x['amount'], reverse=True)
    else:
        print("Invalid option!")
        return
    
    print("\n--- Sorted Expenses ---")
    for expense in sorted_expenses:
        print(f"ID: {expense['id']} | ${expense['amount']:.2f} | {expense['category']} | {expense['date']} | {expense['description']}")


def search_by_description(expenses):
    print("\n--- Search by Description ---")
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    search_term = input("Enter search term: ").strip().lower()
    
    found = [exp for exp in expenses if search_term in exp['description'].lower()]
    
    if not found:
        print(f"No expenses found matching '{search_term}'.")
        return
    
    print(f"\n--- Search Results for '{search_term}' ---")
    for expense in found:
        print(f"\nID: {expense['id']}")
        print(f"Amount: ${expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")
        print("-" * 40)


def filter_by_date_range(expenses):
    print("\n--- Filter by Date Range ---")
    
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    try:
        start_date = input("Enter start date (YYYY-MM-DD): ").strip()
        end_date = input("Enter end date (YYYY-MM-DD): ").strip()
        
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        filtered = [
            exp for exp in expenses 
            if start <= datetime.strptime(exp['date'], '%Y-%m-%d') <= end
        ]
        
        if not filtered:
            print(f"No expenses found between {start_date} and {end_date}.")
            return
        
        print(f"\n--- Expenses from {start_date} to {end_date} ---")
        total = sum(exp['amount'] for exp in filtered)
        
        for expense in filtered:
            print(f"\nID: {expense['id']}")
            print(f"Amount: ${expense['amount']:.2f}")
            print(f"Category: {expense['category']}")
            print(f"Description: {expense['description']}")
            print(f"Date: {expense['date']}")
            print("-" * 40)
        
        print(f"\nTotal for this period: ${total:.2f}")
        
    except ValueError:
        print("Invalid date format! Use YYYY-MM-DD")


def export_to_csv(expenses):
    print("\n--- Export to CSV ---")
    
    if not expenses:
        print("No expenses to export.")
        return
    
    filename = input("Enter filename (without .csv): ").strip()
    if not filename:
        filename = "expenses_export"
    
    filename = f"{filename}.csv"
    
    try:
        with open(filename, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=['id', 'amount', 'category', 'description', 'date'])
            writer.writeheader()
            writer.writerows(expenses)
        
        print(f"✓ Expenses exported to {filename} successfully!")
        
    except Exception as e:
        print(f"Error exporting to CSV: {e}")


def set_budget_limit():
    print("\n--- Set Monthly Budget Limit ---")
    
    try:
        limit = float(input("Enter your monthly budget limit: $"))
        
        if limit <= 0:
            print("Budget must be greater than 0!")
            return None
        
        with open('budget.json', 'w') as file:
            json.dump({'limit': limit}, file)
        
        print(f"✓ Monthly budget limit set to ${limit:.2f}")
        return limit
        
    except ValueError:
        print("Invalid amount! Please enter a valid number.")
        return None


def get_budget_limit():
    try:
        with open('budget.json', 'r') as file:
            data = json.load(file)
            return data.get('limit', None)
    except FileNotFoundError:
        return None


def check_budget_warning(expenses):
    budget_limit = get_budget_limit()
    
    if not budget_limit:
        return
    
    current_month = datetime.now().strftime('%Y-%m')
    
    monthly_expenses = [
        exp for exp in expenses 
        if exp['date'].startswith(current_month)
    ]
    
    total_this_month = sum(exp['amount'] for exp in monthly_expenses)
    
    percentage = (total_this_month / budget_limit) * 100
    
    if percentage >= 100:
        print(f"\n⚠️  WARNING: You've exceeded your budget! (${total_this_month:.2f} / ${budget_limit:.2f})")
    elif percentage >= 80:
        print(f"\n⚠️  WARNING: You've used {percentage:.1f}% of your monthly budget!")
    elif percentage >= 50:
        print(f"\n💡 You've used {percentage:.1f}% of your monthly budget.")


def edit_expense(expenses):
    print("\n--- Edit Expense ---")
    
    if not expenses:
        print("No expenses to edit.")
        return
    
    try:
        expense_id = int(input("Enter the ID of the expense to edit: "))
        
        for expense in expenses:
            if expense['id'] == expense_id:
                print(f"\nCurrent expense details:")
                print(f"Amount: ${expense['amount']:.2f}")
                print(f"Category: {expense['category']}")
                print(f"Description: {expense['description']}")
                print(f"Date: {expense['date']}")
                
                print("\nWhat would you like to edit?")
                print("1. Amount")
                print("2. Category")
                print("3. Description")
                print("4. Date")
                print("5. Cancel")
                
                choice = input("\nChoose option: ")
                
                if choice == '1':
                    new_amount = float(input("Enter new amount: $"))
                    if new_amount > 0:
                        expense['amount'] = new_amount
                        print("✓ Amount updated!")
                    else:
                        print("Invalid amount!")
                elif choice == '2':
                    new_category = input("Enter new category: ").strip()
                    if new_category:
                        expense['category'] = new_category
                        print("✓ Category updated!")
                elif choice == '3':
                    new_description = input("Enter new description: ").strip()
                    if new_description:
                        expense['description'] = new_description
                        print("✓ Description updated!")
                elif choice == '4':
                    new_date = input("Enter new date (YYYY-MM-DD): ").strip()
                    try:
                        datetime.strptime(new_date, '%Y-%m-%d')
                        expense['date'] = new_date
                        print("✓ Date updated!")
                    except ValueError:
                        print("Invalid date format!")
                elif choice == '5':
                    print("Edit cancelled.")
                else:
                    print("Invalid option!")
                
                return
        
        print(f"Expense with ID {expense_id} not found.")
        
    except ValueError:
        print("Invalid input!")


def save_expenses(expenses, filename='expenses.json'):
    try:
        with open(filename, 'w') as file:
            json.dump(expenses, file, indent=4)
        print("✓ Expenses saved to file!")
    except Exception as e:
        print(f"Error saving file: {e}")


def load_expenses(filename='expenses.json'):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error loading file: {e}")
        return []


def main():
    expenses = load_expenses()
    
    if expenses:
        print(f"✓ Loaded {len(expenses)} existing expenses from file.")
    
    budget_limit = get_budget_limit()
    if budget_limit:
        print(f"✓ Monthly budget limit: ${budget_limit:.2f}")

    while True:
        print("\n" + "="*50)
        print("        EXPENSE TRACKER MENU")
        print("="*50)
        print("1.  Add Expense")
        print("2.  View All Expenses")
        print("3.  View Summary")
        print("4.  Delete Expense")
        print("5.  View by Category")
        print("6.  Sort Expenses")
        print("7.  Search by Description")
        print("8.  Filter by Date Range")
        print("9.  Export to CSV")
        print("10. Set Budget Limit")
        print("11. Edit Expense")
        print("12. Exit")
        print("="*50)

        choice = input("\nChoose an option (1-12): ")

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            view_summary(expenses)
        elif choice == '4':
            delete_expense(expenses)
        elif choice == '5':
            view_by_category(expenses)
        elif choice == '6':
            sort_expenses(expenses)
        elif choice == '7':
            search_by_description(expenses)
        elif choice == '8':
            filter_by_date_range(expenses)
        elif choice == '9':
            export_to_csv(expenses)
        elif choice == '10':
            set_budget_limit()
        elif choice == '11':
            edit_expense(expenses)
        elif choice == '12':
            save_expenses(expenses)
            print("\n✓ Thank you for using Expense Tracker!")
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice! Please choose a number between 1-12.")


if __name__ == "__main__":
    main()
