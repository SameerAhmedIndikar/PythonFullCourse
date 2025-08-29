# Problems on Functions
# 1. Write a function that takes a list of numbers and returns the sum of all even numbers in the list.

def sum_of_evens(numbers):
    return sum(num for num in numbers if num % 2 == 0)


# Example usage:
numbers = [1, 2, 3, 4, 5, 6]
result = sum_of_evens(numbers)
print(f"Sum of even numbers: {result}")  # Output: 12

# 2. Write a function that takes a string and returns the number of vowels in the string.
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


# Example usage:
s = "Hello, World!"
result = count_vowels(s)
print(f"Number of vowels: {result}")  # Output: 3

# 3. Write a function that takes a list of strings and returns a new list with the lengths of each string.
def string_lengths(strings):
    return [len(s) for s in strings]



# Example usage:
strings = ["apple", "banana", "cherry"]
result = string_lengths(strings)
print(f"Lengths of strings: {result}")  # Output: [5, 6, 6]



# 4. Write a function that takes a list of numbers and returns a new list with only the unique elements from the original list.
def unique_elements(numbers):
    return list(set(numbers))


# Example usage:
numbers = [1, 2, 2, 3, 4, 4, 5]
result = unique_elements(numbers)
print(f"Unique elements: {result}")  # Output: [1, 2, 3, 4, 5]



# 5. Write a function that takes a list of numbers and returns the maximum number in the list.
def max_number(numbers):
    return max(numbers)


# Example usage:
numbers = [1, 2, 3, 4, 5]
result = max_number(numbers)
print(f"Maximum number: {result}")  # Output: 5


