"""
7_use_cases.py

Practical Use Cases of Iterators and Generators in Python

This file demonstrates practical examples where iterators and generators
can be used effectively for memory efficiency and clean code.
"""

# Use case 1: Reading large files line by line using a generator
def read_large_file(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()

# Example usage (commented out since no file is provided)
# for line in read_large_file('large_file.txt'):
#     print(line)

# Use case 2: Infinite sequence generator (e.g., natural numbers)
def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

# Example usage (commented out to avoid infinite loop)
# for number in infinite_sequence():
#     if number > 10:
#         break
#     print(number)

# Use case 3: Pipeline processing with generators
def integers():
    for i in range(1, 6):
        yield i

def squared(seq):
    for i in seq:
        yield i * i

def negated(seq):
    for i in seq:
        yield -i

print("Pipeline processing with generators:")
pipeline = negated(squared(integers()))
for value in pipeline:
    print(value)
