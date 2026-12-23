
from analysis import (
    total_expenses,
    average_expense,
    highest_expense,
    category_wise_expenses,
    monthly_expenses
)

from database import get_expenses

# Get database records
expenses = get_expenses()

print("----- TESTING EXPENSE TRACKER -----")

# Test 1: Database
assert expenses is not None
print("PASS: Database connection")

# Test 2: Total expenses
total = total_expenses()

assert total >= 0
print("PASS: Total expense calculation")

# Test 3: Average expense
average = average_expense()

assert average >= 0
print("PASS: Average expense calculation")

# Test 4: Highest expense
highest = highest_expense()

if expenses:
    assert highest is not None
    assert highest[4] == max(x[4] for x in expenses)

print("PASS: Highest expense calculation")

# Test 5: Category analysis
category = category_wise_expenses()

assert isinstance(category, dict)
print("PASS: Category analysis")

# Test 6: Monthly analysis
monthly = monthly_expenses()

assert isinstance(monthly, dict)
print("PASS: Monthly analysis")

print("\nALL TESTS COMPLETED!")
