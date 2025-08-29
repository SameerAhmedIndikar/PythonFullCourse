"""
2_Try_Except.py

Basic usage of try and except blocks to handle exceptions.
"""

print("Basic try-except example")

try:
    x = int(input("Enter a number: "))
    y = 10 / x
    print(f"Result is {y}")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input, please enter a number.")

print("Program continues after exception handling.")
