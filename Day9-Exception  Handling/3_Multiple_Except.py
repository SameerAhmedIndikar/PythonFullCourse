"""
3_Multiple_Except.py

Handling multiple exceptions in a single try block.
"""

print("Handling multiple exceptions")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input, please enter integers.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
else:
    print(f"Result is {result}")

print("Program continues after handling exceptions.")
