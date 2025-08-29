"""
13_Debugging_Exceptions.py

Techniques for debugging exceptions in Python.
"""

import traceback

print("Debugging exceptions example")

def faulty_function():
    return 1 / 0

try:
    faulty_function()
except Exception as e:
    print(f"Caught exception: {e}")
    print("Traceback details:")
    traceback.print_exc()

print("Program continues after debugging exceptions.")
