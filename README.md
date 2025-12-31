# Personal Finance Tracker 💰

A simple yet powerful CLI-based personal finance tracker to help you manage your income, expenses, and savings.

## Features

- **Transaction Tracking**: Easily add income and expenses.
- **Financial Summaries**: Get instant reports on your total income, expenses, and current balance.
- **Category Breakdown**: See exactly where your money is going with category-based expense analysis.
- **Data Persistence**: All data is saved locally in a CSV format for easy export and backup.

## Installation

```bash
pip install pandas
```

## Usage

```python
from src.tracker import FinanceTracker

# Initialize the tracker
tracker = FinanceTracker()

# Add an income
tracker.add_transaction('Salary', 'Monthly Salary', 5000, 'Income')

# Add an expense
tracker.add_transaction('Rent', 'Monthly Rent', 1200, 'Expense')

# Get summary
print(tracker.get_summary())

# Get category breakdown
print(tracker.get_category_breakdown())
```

## Project Structure

```
finance-tracker/
├── src/
│   └── tracker.py     # Core logic
├── data/              # CSV data storage
├── tests/             # Unit tests
├── README.md          # Documentation
└── requirements.txt   # Dependencies
```

## License

MIT
