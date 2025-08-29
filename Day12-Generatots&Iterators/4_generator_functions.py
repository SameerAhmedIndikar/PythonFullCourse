"""
4_generator_functions.py

Generator Functions and the 'yield' Keyword in Python

This file explains how to create generator functions using the 'yield' keyword,
and how generators differ from regular functions.
"""

# Generator function example: yields squares of numbers up to n
def square_generator(n):
    for i in range(n):
        yield i * i

print("Squares generated using generator function:")
for square in square_generator(5):
    print(square)

# Explanation:
# When a generator function is called, it returns a generator object without executing the function.
# The function execution starts when next() is called on the generator object.
# The 'yield' statement pauses the function, returning a value, and retains the function's state for resumption.

# example
def count_up_to(n):
    num = 1
    while num <= n:
        yield num     # Pause & return the value
        num += 1

for val in count_up_to(5):
    print(val)
# Explanation: The generator function 'count_up_to' generates numbers from 1 to n (inclusive) using the 'yield' keyword.
# The 'yield' keyword allows the function to return a value and pause its execution,
# The count_up_to generator yields numbers from 1 to n.