"""
8_Exercise.py

Exercises on Iterators and Generators in Python

This file contains 10 problem questions related to iterators and generators,
each followed by a solution program.
"""

# 1. Write a generator that yields the first n even numbers.
def even_numbers(n):
    for i in range(n):
        yield 2 * i

# 2. Create a custom iterator class that iterates over the characters of a string in reverse.
class ReverseString:
    def __init__(self, string):
        self.string = string
        self.index = len(string)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index == 0:
            raise StopIteration
        self.index -= 1
        return self.string[self.index]

# 3. Write a generator function that yields Fibonacci numbers up to a maximum value.
def fibonacci(max_value):
    a, b = 0, 1
    while a <= max_value:
        yield a
        a, b = b, a + b

# 4. Implement a generator expression that yields squares of numbers from 0 to 9.
squares_gen = (x * x for x in range(10))

# 5. Create a generator that yields lines from a file (simulate with a list of strings).
def file_line_generator(lines):
    for line in lines:
        yield line

# 6. Write a custom iterator that cycles through a list indefinitely.
class CycleList:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if not self.data:
            raise StopIteration
        value = self.data[self.index]
        self.index = (self.index + 1) % len(self.data)
        return value

# 7. Write a generator that yields prime numbers up to n.
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def prime_generator(n):
    for num in range(2, n + 1):
        if is_prime(num):
            yield num

# 8. Create a generator that yields the cumulative sum of numbers from a list.
def cumulative_sum(numbers):
    total = 0
    for num in numbers:
        total += num
        yield total

# 9. Write a generator function that yields the lines of a text in uppercase.
def uppercase_lines(lines):
    for line in lines:
        yield line.upper()

# 10. Implement a generator that yields the factorial of numbers from 1 to n.
def factorial_generator(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
        yield fact

# Example usage of some exercises:
if __name__ == "__main__":
    print("Exercise 1: First 5 even numbers")
    for num in even_numbers(5):
        print(num)

    print("\nExercise 2: Reverse string iterator for 'hello'")
    for char in ReverseString("hello"):
        print(char)

    print("\nExercise 3: Fibonacci numbers up to 20")
    for num in fibonacci(20):
        print(num)

    print("\nExercise 4: Squares using generator expression")
    for square in squares_gen:
        print(square)

    print("\nExercise 7: Prime numbers up to 20")
    for prime in prime_generator(20):
        print(prime)

    print("\nExercise 10: Factorials up to 5")
    for fact in factorial_generator(5):
        print(fact)
