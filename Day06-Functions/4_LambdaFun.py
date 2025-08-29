  # Lambda Functions in Python
# Lambda functions are small anonymous functions defined with the lambda keyword.
# They can have any number of arguments but only one expression.
# Lambda functions are often used for short, simple functions that are used temporarily.

# Syntax:
# lambda arguments: expression

# Example 1: A lambda function that adds 10 to the input
add_10 = lambda x,y: x + y
print(add_10(100,200))  # Output: 15

# Example 2: A lambda function with two arguments that multiplies them
multiply = lambda x, y: x * y
print(multiply(3, 4))  # Output: 12

# Using lambda with built-in functions like map(), filter(), and sorted()

# map() applies a function to all items in an iterable
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

# filter() filters items in an iterable based on a function that returns True or False
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]

# sorted() with a lambda as the key to sort by the second element in tuples
pairs = [(1, 'one'), (2, 'two'), (3, 'three'), (4, 'four')]
sorted_pairs = sorted(pairs, key=lambda pair: pair[1])
print(sorted_pairs)  # Output: [(4, 'four'), (1, 'one'), (3, 'three'), (2, 'two')]
