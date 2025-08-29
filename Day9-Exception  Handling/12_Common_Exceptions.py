"""
12_Common_Exceptions.py

Common built-in exceptions in Python and examples of when they occur.
"""

print("Common built-in exceptions")

# ZeroDivisionError
try:
    x = 1 / 0
except ZeroDivisionError as e:
    print(f"Caught exception: {e}")

# IndexError
try:
    lst = [1, 2, 3]
    print(lst[5])
except IndexError as e:
    print(f"Caught exception: {e}")

# KeyError
try:
    d = {'a': 1}
    print(d['b'])
except KeyError as e:
    print(f"Caught exception: {e}")

# ValueError
try:
    int("abc")
except ValueError as e:
    print(f"Caught exception: {e}")

print("Program continues after common exceptions demonstration.")
