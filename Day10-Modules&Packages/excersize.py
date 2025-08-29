# excersize.py
# Exercises covering Modules & Packages concepts with solutions

# 1. What is a module? Create a simple module with a function and use it.
# Solution:
# Create a file named mymodule.py with:
# def greet():
#     print("Hello from mymodule!")
# Then import and use it:
import mymodule

mymodule.greet()

# 2. How to import specific functions from a module?
# Solution:
from math import sqrt
print("Square root of 25 is", sqrt(25))

# 3. How to create a package and use it?
# Solution:
# Create a directory mypackage with __init__.py and module1.py
# In module1.py:
# def hello():
#     print("Hello from module1 in mypackage")
# Then import and use:
from mypackage import module1
module1.hello()

# 4. What is the role of __init__.py?
# Solution:
# It makes a directory a package and can expose selected functions.
# Example:
# from .module1 import hello
# Then you can do:
# from mypackage import hello

# 5. How to use relative imports within packages?
# Solution:
# Use dot notation like:
# from .module1 import hello
# or
# from ..subpackage.module2 import func

# 6. How to check Python module search path?
# Solution:
import sys
print(sys.path)

# 7. How to reload a module?
# Solution:
import importlib
import mymodule
importlib.reload(mymodule)

# 8. Use standard library modules like os, datetime, random
import os
import datetime
import random

print("Current directory:", os.getcwd())
print("Current date and time:", datetime.datetime.now())
print("Random number between 1 and 10:", random.randint(1, 10))

# 9. Practical example combining modules and packages
# Assume mypackage has math_ops.py and string_ops.py with functions add and shout
# from mypackage import math_ops, string_ops
# print(math_ops.add(2, 3))
# print(string_ops.shout("hello"))
