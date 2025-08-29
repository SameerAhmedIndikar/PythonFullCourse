"""
5_generator_expressions.py

Generator Expressions in Python

This file explains generator expressions, which provide a concise way to create generators,
similar to list comprehensions but with lazy evaluation.
"""

# List comprehension example
squares_list = [x * x for x in range(5)]
print("List comprehension (squares):", squares_list)

# Generator expression example
squares_gen = (x * x for x in range(5))
print("Generator expression (squares):", squares_gen)

print("Iterating over generator expression:")
for square in squares_gen:
    print(square)

# Benefits of generator expressions:
# - They do not store the entire list in memory.
# - Useful for large data sets or streams.

# Example: Using generator expression with sum()
sum_of_squares = sum(x * x for x in range(10))
print("\nSum of squares from 0 to 9:", sum_of_squares)
