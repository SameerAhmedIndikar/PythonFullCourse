"""
4_Else_Block.py

Using else block with try-except.

The else block runs if no exceptions are raised in the try block.
"""

print("Using else block")

try:
    num = int(input("Enter a positive number: "))
    if num < 0:
        raise ValueError("Negative number entered")
except ValueError as e:
    print(f"Error: {e}")
else:
    print(f"You entered {num}, which is a positive number.")

print("Program continues after else block.")
