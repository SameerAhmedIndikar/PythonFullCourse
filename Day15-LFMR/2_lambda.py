"""
Lambda Functions in Python

Lambda functions are small anonymous functions defined with the lambda keyword.
They can have any number of arguments but only one expression.
The expression is evaluated and returned.

Syntax:
lambda arguments: expression

Example:
"""

# A lambda function that adds 10 to the input argument
add_10 = lambda x: x + 10
print(add_10(5))  # Output: 15

# A lambda function that multiplies two arguments
multiply = lambda x, y: x * y
print(multiply(2, 3))  # Output: 6

# Using lambda with sorted() to sort a list of tuples by the second element
pairs = [(1, 'one'), (2, 'two'), (3, 'three'), (4, 'four')]
pairs_sorted = sorted(pairs, key=lambda pair: pair[1])
print(pairs_sorted)  # Output: [(4, 'four'), (1, 'one'), (3, 'three'), (2, 'two')]
