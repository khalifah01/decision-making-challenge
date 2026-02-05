# age_validator.py

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age entered.")
elif age < 18:
    print("Access Denied: Underage.")
elif age <= 65:
    print("Access Granted: Eligible.")
else:
    print("Access Granted: Senior Citizen.")
