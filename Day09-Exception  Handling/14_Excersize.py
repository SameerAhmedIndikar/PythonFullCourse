"""
14_Excersize.py

10 Problem Questions with Solutions covering all concepts of Exception Handling in Python.
"""

# 1. Basic try-except to handle division by zero.
print("Exercise 1: Basic try-except to handle division by zero.")

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."

print(divide(10, 0))
print()

# 2. Handling multiple exceptions (ValueError, ZeroDivisionError).
print("Exercise 2: Handling multiple exceptions.")

def input_and_divide():
    try:
        x = int(input("Enter a number: "))
        result = 10 / x
        print(f"Result is {result}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except ValueError:
        print("Error: Invalid input, please enter a number.")

# Uncomment below to test interactively
# input_and_divide()
print()

# 3. Using else block in try-except.
print("Exercise 3: Using else block.")

try:
    num = 5
    if num < 0:
        raise ValueError("Negative number entered")
except ValueError as e:
    print(f"Error: {e}")
else:
    print(f"You entered {num}, which is a positive number.")
print()

# 4. Using finally block for cleanup.
print("Exercise 4: Using finally block.")

try:
    f = open("testfile.txt", "r")
    content = f.read()
except FileNotFoundError:
    print("File not found.")
else:
    print("File content read successfully.")
finally:
    print("Executing finally block.")
    try:
        f.close()
    except NameError:
        print("File was never opened.")
print()

# 5. Raising exceptions manually.
print("Exercise 5: Raising exceptions manually.")

def check_age(age):
    if age < 18:
        raise ValueError("Age must be at least 18.")
    else:
        print("Age is valid.")

try:
    check_age(15)
except ValueError as e:
    print(f"Caught an exception: {e}")
print()

# 6. Creating and using custom exceptions.
print("Exercise 6: Creating and using custom exceptions.")

class BankBalanceError(Exception):
    def __init__(self, balance, message="Insufficient balance!"):
        self.balance = balance
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message} Your balance: ₹{self.balance}"

def withdraw(amount, balance):
    if amount > balance:
        raise BankBalanceError(balance)
    print("Withdrawal successful.")

try:
    withdraw(1000, 500)
except BankBalanceError as e:
    print(e)
print()

# 7. Demonstrating exception propagation.
print("Exercise 7: Exception propagation.")

def level1():
    level2()

def level2():
    level3()

def level3():
    raise ValueError("An error occurred in level3")

try:
    level1()
except ValueError as e:
    print(f"Caught propagated exception: {e}")
print()

# 8. Demonstrating exception chaining.
print("Exercise 8: Exception chaining.")

def func1():
    try:
        x = 1 / 0
    except ZeroDivisionError as e:
        raise ValueError("Value error occurred") from e

try:
    func1()
except ValueError as e:
    print(f"Caught exception: {e}")
    print(f"Original exception: {e.__cause__}")
print()

# 9. Using context managers with exception handling.
print("Exercise 9: Context managers with exception handling.")

class ManagedFile:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, 'r')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            print(f"Exception caught in __exit__: {exc_val}")
        self.file.close()
        return False  # Propagate exception if any

try:
    with ManagedFile('testfile.txt') as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("File not found.")
print()

# 10. Debugging exceptions with traceback.
print("Exercise 10: Debugging exceptions with traceback.")

import traceback

def faulty_function():
    return 1 / 0

try:
    faulty_function()
except Exception as e:
    print(f"Caught exception: {e}")
    print("Traceback details:")
    traceback.print_exc()

print("End of exercises.")
