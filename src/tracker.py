import pandas as pd
import os
from datetime import datetime

class FinanceTracker:
    def __init__(self, data_file='data/finance_data.csv'):
        self.data_file = data_file
        self.ensure_data_file()
        self.load_data()

    def ensure_data_file(self):
        """Create the data directory and file if they don't exist."""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            df = pd.DataFrame(columns=['Date', 'Category', 'Description', 'Amount', 'Type'])
            df.to_csv(self.data_file, index=False)

    def load_data(self):
        """Load the financial data from CSV."""
        self.df = pd.read_csv(self.data_file)

    def add_transaction(self, category, description, amount, trans_type):
        """Add a new transaction (Income or Expense)."""
        new_row = {
            'Date': datetime.now().strftime('%Y-%m-%d'),
            'Category': category,
            'Description': description,
            'Amount': float(amount),
            'Type': trans_type
        }
        self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)
        self.save_data()
        print(f"Added {trans_type}: {description} (${amount})")

    def save_data(self):
        """Save the data to CSV."""
        self.df.to_csv(self.data_file, index=False)

    def get_summary(self):
        """Get a summary of total income, expenses, and balance."""
        if self.df.empty:
            return "No transactions found."
        
        income = self.df[self.df['Type'] == 'Income']['Amount'].sum()
        expenses = self.df[self.df['Type'] == 'Expense']['Amount'].sum()
        balance = income - expenses
        
        summary = {
            'Total Income': income,
            'Total Expenses': expenses,
            'Current Balance': balance
        }
        return summary

    def get_category_breakdown(self):
        """Get expenses broken down by category."""
        expenses_df = self.df[self.df['Type'] == 'Expense']
        if expenses_df.empty:
            return "No expenses found."
        return expenses_df.groupby('Category')['Amount'].sum().to_dict()

if __name__ == "__main__":
    tracker = FinanceTracker()
    # Example usage
    if tracker.df.empty:
        tracker.add_transaction('Salary', 'Monthly Pay', 5000, 'Income')
        tracker.add_transaction('Rent', 'Apartment Rent', 1500, 'Expense')
        tracker.add_transaction('Food', 'Groceries', 200, 'Expense')
    
    print("\n--- Financial Summary ---")
    print(tracker.get_summary())
    print("\n--- Category Breakdown ---")
    print(tracker.get_category_breakdown())
