"""
Filter Function in Python

The filter() function constructs an iterator from elements of an iterable for which a function returns true.

Syntax:
filter(function, iterable)

- function: a function that tests if each element of the iterable should be included in the result.
- iterable: any iterable (list, tuple, etc.)

Example:
"""

# A function that checks if a number is even
def is_even(n):
    return n % 2 == 0

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Using filter with a named function
even_numbers = filter(is_even, numbers)
print(list(even_numbers))  # Output: [2, 4, 6, 8, 10]

# Using filter with a lambda function
even_numbers_lambda = filter(lambda x: x % 2 == 0, numbers)
print(list(even_numbers_lambda))  # Output: [2, 4, 6, 8, 10]
