# 3_import_module.py
# Importing Modules in Python

# Different ways to import modules

# 1. Import the whole module
import math
print("Square root of 16 is", math.sqrt(16))

# 2. Import specific functions or variables
from math import pow
print("2 raised to 3 is", pow(2, 3))

# 3. Import with alias
import math as m
print("Cosine of 0 is", m.cos(0))
