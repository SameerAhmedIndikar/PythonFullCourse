# 2_create_module.py
# Creating and Using Modules

# This file demonstrates how to create a module and use it.

# Suppose we have a module named mymodule.py with the following content:
# def add(a, b):
#     return a + b

# We can import and use it as follows:

import mymodule  # Assuming mymodule.py is in the same directory

def main():
    result = mymodule.add(5, 3)
    print(f"Result of add function from mymodule: {result}")

if __name__ == "__main__":
    main()
