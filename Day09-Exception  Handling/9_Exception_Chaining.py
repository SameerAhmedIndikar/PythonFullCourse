"""
9_Exception_Chaining.py

Demonstrating exception chaining using the 'from' keyword.
"""

print("Exception chaining example")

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

print("Program continues after exception chaining.")
