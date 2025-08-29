# Built-in Functions in Python
# Python provides many built-in functions that are always available for use.
# These functions perform common tasks and save time by not requiring you to write them yourself.

# Examples of commonly used built-in functions:

# abs() - returns the absolute value of a number
print(abs(-7))  # Output: 7

# len() - returns the length of an object (string, list, tuple, etc.)
print(len("Hello"))  # Output: 5
print(len([1, 2, 3, 4]))  # Output: 4

# max() and min() - return the maximum and minimum value from a list or arguments
print(max(3, 7, 2))  # Output: 7
print(min([5, 1, 9, 6]))  # Output: 1

# sum() - returns the sum of all items in an iterable
print(sum([1, 2, 3, 4, 5]))  # Output: 15

# round() - rounds a floating point number to the nearest integer or specified decimal places
print(round(3.14159, 2))  # Output: 3.14

# type() - returns the type of an object
print(type(42))  # Output: <class 'int'>
print(type("Hello"))  # Output: <class 'str'>

# sorted() - returns a sorted list from the items in an iterable
print(sorted([3, 1, 4, 2]))  # Output: [1, 2, 3, 4]

# range() - generates a sequence of numbers
for i in range(1, 6):
    print(i, end=" ")  # Output: 1 2 3 4 5
print()

# isinstance() - checks if an object is an instance of a class or a tuple of classes
print(isinstance(5, int))  # Output: True
print(isinstance("Hello",int))  # Output: True

# help() - displays the documentation of a function or module
# Uncomment the line below to see help for the len() function
# help(len)
