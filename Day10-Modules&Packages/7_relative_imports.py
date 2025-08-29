# 7_relative_imports.py
# Relative Imports in Python Packages

# Relative imports use dot notation to import modules relative to the current module.

# Example structure:
# mypackage/
#   __init__.py
#   module1.py
#   subpackage/
#     __init__.py
#     module2.py

# In module2.py, you can import module1 using relative import:
# from .. import module1

# This file demonstrates relative import usage.

# Note: Relative imports work only within packages.

# Example usage (assuming this file is inside a package):
# from .module1 import greet
# from ..subpackage.module2 import some_function

print("Relative imports are used within packages using dot notation.")
