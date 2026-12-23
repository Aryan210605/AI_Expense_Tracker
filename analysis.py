
from database import get_expenses

# 1. Calculate total expenses
def total_expenses():
    expenses = get_expenses()

    total = 0

    for expense in expenses:
        total += expense[4]

    return total


# 2. Calculate average expense
def average_expense():
    expenses = get_expenses()

    if len(expenses) == 0:
        return 0

    return total_expenses() / len(expenses)


# 3. Find highest expense
def highest_expense():
    expenses = get_expenses()

    if len(expenses) == 0:
        return None

    return max(expenses, key=lambda x: x[4])


# 4. Calculate category-wise expenses
def category_wise_expenses():
    expenses = get_expenses()

    category_totals = {}

    for expense in expenses:
        category = expense[3]
        amount = expense[4]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


# Display results
print("Total Expenses:", total_expenses())
print("Average Expense:", average_expense())
print("Highest Expense:", highest_expense())
print("Category Wise Expenses:", category_wise_expenses())


from collections import defaultdict

def monthly_expenses():
    expenses = get_expenses()

    monthly_totals = defaultdict(float)

    for expense in expenses:
        date = expense[1]
        amount = expense[4]

        month = date[:7]  # YYYY-MM

        monthly_totals[month] += amount

    return dict(monthly_totals)



print("\n----- EXPENSE ANALYSIS -----")

print("Total Expenses:", total_expenses())

print("Average Expense:", average_expense())

print("Highest Expense:", highest_expense())

print("Category Wise Expenses:", category_wise_expenses())

print("Monthly Expenses:", monthly_expenses())


def highest_spending_category():
    import sqlite3
    import pandas as pd

    conn = sqlite3.connect("expenses.db")

    df = pd.read_sql_query(
        "SELECT category, SUM(amount) as total FROM expenses GROUP BY category ORDER BY total DESC",
        conn
    )

    conn.close()

    if df.empty:
        return None

    return df.iloc[0]["category"], df.iloc[0]["total"]
