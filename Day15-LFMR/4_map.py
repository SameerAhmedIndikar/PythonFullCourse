"""
Map Function in Python

The map() function applies a given function to all items in an iterable and returns a map object (an iterator).

Syntax:
map(function, iterable, ...)

- function: a function that is applied to each item of the iterable.
- iterable: one or more iterables.

Example:
"""

numbers = [1, 2, 3, 4, 5]

# Using map with a named function
def square(n):
    return n * n

squared_numbers = map(square, numbers)
print(list(squared_numbers))  # Output: [1, 4, 9, 16, 25]

# Using map with a lambda function
squared_numbers_lambda = map(lambda x: x * x, numbers)
print(list(squared_numbers_lambda))  # Output: [1, 4, 9, 16, 25]

# Using map with multiple iterables
numbers1 = [1, 2, 3]
numbers2 = [4, 5, 6]

summed = map(lambda x, y: x + y, numbers1, numbers2)
print(list(summed))  # Output: [5, 7, 9]
