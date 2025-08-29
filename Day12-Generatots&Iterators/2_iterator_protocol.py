"""
2_iterator_protocol.py

Understanding the Iterator Protocol in Python

This file explains the iterator protocol, which consists of the __iter__() and __next__() methods,
and how Python uses these methods to iterate over objects.
"""

# Iterator Protocol:
# An object is called an iterator if it implements two methods:
# - __iter__(): Returns the iterator object itself. This is used in cases where an iterable returns an iterator.
# - __next__(): Returns the next item from the container. If there are no further items, it raises StopIteration.

# Example: Using iterator protocol with a list
my_list = [10, 20, 30]

# Get an iterator from the list
my_iter = iter(my_list)

print("Iterating using iterator protocol:")
while True:
    try:
        # Get the next item
        item = next(my_iter)
        print(item)
    except StopIteration:
        # If no more items, break the loop
        break

# Custom iterable class implementing iterator protocol
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        # The __iter__ method returns the iterator object itself
        return self

    def __next__(self):
        # Return the next item or raise StopIteration
        if self.current <= 0:
            raise StopIteration
        else:
            val = self.current
            self.current -= 1
            return val

print("\nUsing custom iterator class CountDown:")
for number in CountDown(5):
    print(number)
