# expense_tracker.py

expense_limit = 100000  # monthly budget

expenses = float(input("Enter your total expenses: "))

if expenses > expense_limit:
    print("Warning ⚠️: You have exceeded your budget!")
else:
    print("Good job 👍: Expenses are within budget.")
