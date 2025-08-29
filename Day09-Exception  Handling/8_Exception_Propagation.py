"""
8_Exception_Propagation.py

Demonstrating exception propagation through function calls.
"""

print("Exception propagation example")

def level1():
    level2()

def level2():
    level3()

def level3():
    # This will raise an exception
    raise ValueError("An error occurred in level3")

try:
    level1()
except ValueError as e:
    print(f"Caught propagated exception: {e}")

print("Program continues after exception propagation.")
