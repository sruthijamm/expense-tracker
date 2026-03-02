markdown# Expense Tracker

A simple command-line application to track your personal expenses built with Python.

## Description

This expense tracker helps you manage your daily expenses by allowing you to add, view, edit, and delete expense records. You can also generate summaries, filter expenses by category or date, and export your data to CSV files. The application includes a budget limit feature that warns you when you're approaching or exceeding your monthly budget.

## Features

- Add new expenses with amount, category, description, and date
- View all expenses in a detailed list
- Edit existing expenses
- Delete expenses by ID
- Generate spending summaries with category breakdowns
- Filter expenses by category
- Search expenses by description
- Filter expenses by date range
- Sort expenses by date or amount
- Export data to CSV format
- Set monthly budget limits with automatic warnings
- Automatic data saving to JSON file

## Installation

### Prerequisites
- Python 3.6 or higher

### Setup
1. Download or clone this repository
2. Navigate to the project folder
```bash
cd expense_tracker
```

## Usage

Run the application:
```bash
python3 expense_tracker.py
```

Follow the on-screen menu to:
1. Add a new expense
2. View all your expenses
3. See a spending summary
4. Delete an expense
5. Filter by category
6. Sort your expenses
7. Search by description
8. Filter by date range
9. Export to CSV
10. Set a monthly budget
11. Edit an expense
12. Exit (saves automatically)

### Example
```
--- Welcome to Expense Tracker ---
1. Add Expense
2. View All Expenses
3. View Summary
...

Choose an option (1-12): 1

--- Add New Expense ---
Enter amount: $25.50
Enter category: Food
Enter description: Lunch at cafe
Enter date (YYYY-MM-DD): 2025-02-24

✓ Expense added successfully!
```

## File Structure
```
expense_tracker/
├── expense_tracker.py    # Main application
├── expenses.json         # Data storage (auto-generated)
├── budget.json          # Budget settings (auto-generated)
└── README.md            # This file
```

## Technologies Used

- Python 3
- JSON for data storage
- CSV for data export
- datetime module for date handling

## What I Learned

This project helped me practice:
- Working with functions and parameters
- Using lists and dictionaries to organize data
- Reading and writing files (JSON and CSV)
- Handling user input and errors
- Working with dates and times
- Using loops and conditional statements
- List comprehensions and lambda functions

## Future Improvements

- Add a graphical user interface (GUI)
- Support for multiple users
- Data visualization with charts
- Recurring expense tracking
- Mobile app version
- Cloud storage integration

## License

This project is free to use for learning purposes.

## Author

Created as a learning project to practice Python fundamentals.

## Contact

Feel free to reach out if you have questions or suggestions!
Email: sruthijamm@gmail.com
Check out my website: sruthijamm.com
