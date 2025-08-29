# 10_practical_example.py
# Practical Example: Using Modules and Packages Together

# Assume we have a package named 'mypackage' with modules 'math_ops.py' and 'string_ops.py'

# math_ops.py
# def add(a, b):
#     return a + b

# string_ops.py
# def shout(text):
#     return text.upper() + "!"

from mypackage import math_ops, string_ops

def main():
    print("Add 2 + 3 =", math_ops.add(2, 3))
    print(string_ops.shout("hello"))

if __name__ == "__main__":
    main()
