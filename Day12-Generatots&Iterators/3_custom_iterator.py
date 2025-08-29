"""
3_custom_iterator.py

Creating Custom Iterator Classes in Python

This file demonstrates how to create custom iterator classes by implementing
the iterator protocol (__iter__ and __next__) and how to use them.
"""

#  Example: Custom Iterator for Even Numbers Upto N
class EvenNumbers:
    def __init__(self, max_num):
        self.max = max_num     # Set the maximum number
        self.num = 0           # Start from 0 (first even number)

    def __iter__(self):
        return self            # Return the iterator object itself

    def __next__(self):
        if self.num <= self.max:
            even = self.num            # Store current even number
            self.num += 2              # Move to next even number
            return even
        else:
            raise StopIteration        # Stop when the limit is crossed


# Example usage of the EvenNumbers iterator
evens = EvenNumbers(10)

for number in evens:
    print(number)
# Output: 0, 2, 4, 6, 8, 10