"""
1_intro.py

Introduction to Iterators and Generators in Python

This file explains the basic concepts of iterators and generators,
their importance, and how they help in efficient looping and memory management.
"""

# What is an Iterator?
# An iterator is an object that can be iterated upon, meaning that you can traverse through all the values.

# Example of an iterable (list)
my_list = [1, 2, 3, 4]

# Using an iterator to traverse the list
my_iter = iter(my_list)  # Get an iterator from the iterable

print("Using iterator to traverse a list:")
print(my_iter)  # Output: <list_iterator object at 0x...>
print(next(my_iter))  # Output: 1
print(next(my_iter))  # Output: 2
print(next(my_iter))  # Output: 3
print(next(my_iter))  # Output: 4
# next(my_iter)  # This would raise StopIteration

# What is a Generator?
# A generator is a special type of iterator that is defined with a function using the 'yield' keyword.
# Generators allow you to declare a function that behaves like an iterator.

def simple_generator():
    yield 1
    yield 2
    yield 3

gen = simple_generator()

print("\nUsing generator to yield values:")
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2
print(next(gen))  # Output: 3
# next(gen)  # This would raise StopIteration

# Benefits of Generators:
# - They generate values on the fly and do not store the entire sequence in memory.
# - Useful for large datasets or streams of data.
