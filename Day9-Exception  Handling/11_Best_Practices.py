"""
11_Best_Practices.py

Best practices and tips for exception handling in Python.
"""

print("Best practices for exception handling")

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None

# Avoid catching general exceptions unless necessary
try:
    x = int(input("Enter a number: "))
    result = divide(10, x)
    if result is not None:
        print(f"Result is {result}")
except ValueError:
    print("Error: Invalid input.")

# Use specific exceptions
# Clean up resources using finally or context managers
# Log exceptions for debugging
# Avoid using bare except clauses

print("Program continues after best practices demonstration.")
