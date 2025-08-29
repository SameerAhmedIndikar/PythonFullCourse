# 6_init_py.py
# Understanding __init__.py in Python Packages

# The __init__.py file makes a directory a Python package.
# It can be empty or execute initialization code for the package.

# Example:

# mypackage/
#   __init__.py
#   module1.py

# __init__.py can define what is exposed when importing the package

# __init__.py content example:
# from .module1 import greet

# Then you can do:
# from mypackage import greet

# This file demonstrates importing from a package with __init__.py

from mypackage import greet

def main():
    greet()

if __name__ == "__main__":
    main()
