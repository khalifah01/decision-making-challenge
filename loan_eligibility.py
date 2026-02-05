# loan_eligibility.py

age = int(input("Enter your age: "))
income = float(input("Enter your monthly income: "))

if age >= 21 and income >= 50000:
    print("Loan Approved ✅")
else:
    print("Loan Not Approved ❌")
