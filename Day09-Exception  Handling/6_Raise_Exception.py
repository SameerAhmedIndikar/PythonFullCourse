"""
6_Raise_Exception.py

Raising exceptions manually using raise keyword.
"""

print("Raising exceptions manually")

def check_age(age):
    if age < 18:
        raise ValueError("Age must be at least 18.")
    else:
        print("Age is valid.")

try:
    check_age(15)
except ValueError as e:
    print(f"Caught an exception: {e}")

print("Program continues after raising exceptions.")
