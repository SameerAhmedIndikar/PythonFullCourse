"""
Exercise: Lambda, Filter, Map, and Reduce in Python

This file contains 10 programming questions related to lambda functions, filter, map, and reduce,
along with their answer code.

1. Write a lambda function to add 5 to a number.
answer = lambda x: x + 5
print(answer(10))  # Output: 15

2. Use filter to get all odd numbers from a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)  # Output: [1, 3, 5, 7, 9]

3. Use map to square all numbers in a list.
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

4. Use reduce to find the product of all numbers in a list.
from functools import reduce
product = reduce(lambda x, y: x * y, numbers)
print(product)  # Output: 3628800

5. Write a lambda function to check if a string is palindrome.
is_palindrome = lambda s: s == s[::-1]
print(is_palindrome("radar"))  # Output: True
print(is_palindrome("hello"))  # Output: False

6. Use filter to get all strings with length greater than 3.
words = ["apple", "bat", "cat", "dog", "elephant"]
long_words = list(filter(lambda w: len(w) > 3, words))
print(long_words)  # Output: ['apple', 'elephant']

7. Use map to convert all strings in a list to uppercase.
upper_words = list(map(lambda w: w.upper(), words))
print(upper_words)  # Output: ['APPLE', 'BAT', 'CAT', 'DOG', 'ELEPHANT']

8. Use reduce to find the longest string in a list.
longest_word = reduce(lambda a, b: a if len(a) > len(b) else b, words)
print(longest_word)  # Output: 'elephant'

9. Write a lambda function to multiply two numbers.
multiply = lambda x, y: x * y
print(multiply(4, 5))  # Output: 20

10. Use map and filter together to get squares of even numbers from a list.
even_squares = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
print(even_squares)  # Output: [4, 16, 36, 64, 100]
"""
