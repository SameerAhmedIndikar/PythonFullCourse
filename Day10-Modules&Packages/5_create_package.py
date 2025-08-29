# 5_create_package.py
# Creating Packages in Python

# A package is a directory containing a special __init__.py file and other modules.

# Example structure:
# mypackage/
#   __init__.py
#   module1.py
#   module2.py

# This file demonstrates how to use a package.

# Assuming mypackage is in the same directory and has module1.py with a function greet()

from mypackage import module1

def main():
    module1.greet()

if __name__ == "__main__":
    main()
