"""
Reduce Function in Python

The reduce() function applies a rolling computation to sequential pairs of values in an iterable.
It is part of the functools module.

Syntax:
functools.reduce(function, iterable[, initializer])

- function: a function of two arguments that will be applied cumulatively to the items of the iterable.
- iterable: the iterable to reduce.
- initializer: (optional) a value that is used as the initial accumulator.

Example:
"""

from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Using reduce to compute the sum of numbers
sum_numbers = reduce(lambda x, y: x + y, numbers)
print(sum_numbers)  # Output: 15

# Using reduce to compute the product of numbers
product_numbers = reduce(lambda x, y: x * y, numbers)
print(product_numbers)  # Output: 120

# Using reduce with an initializer
sum_with_init = reduce(lambda x, y: x + y, numbers, 10)
print(sum_with_init)  # Output: 25
