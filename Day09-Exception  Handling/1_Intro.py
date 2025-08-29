"""
1_Intro.py

Introduction to Exception Handling in Python

This file explains what exceptions are and why exception handling is important.
"""

# What is an Exception?
# An exception is an error that occurs during the execution of a program.
# When an exception occurs, the normal flow of the program is interrupted.

print("Introduction to Exception Handling")

# Example: Division by zero raises an exception
def divide(a, b):
    return a / b

try:
    result = divide(10, 0)
except ZeroDivisionError as e:
    print(f"Caught an exception: {e}")

print("Program continues after handling the exception.")
