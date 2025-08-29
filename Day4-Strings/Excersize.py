# Exercise 1: Reverse a given string
def reverse_string(s):
    return s[::-1]

# Example
print("Reversed String:", reverse_string("hello"))

# Exercise 2: Check if a string is a palindrome
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

# Example
print("Is Palindrome:", is_palindrome("A man a plan a canal Panama"))

# Exercise 3: Count the number of vowels in a string
def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

# Example
print("Number of Vowels:", count_vowels("hello world"))

# Exercise 4: Replace all occurrences of a substring in a string
def replace_substring(s, old, new):
    return s.replace(old, new)

# Example
print("Replaced String:", replace_substring("hello world", "world", "Python"))

# Exercise 5: Find the frequency of each character in a string
def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

# Example
print("Character Frequency:", char_frequency("hello world"))

# Exercise 6: Check if a string contains only digits
def is_digit_only(s):
    return s.isdigit()

# Example
print("Is Digit Only:", is_digit_only("12345"))

# Exercise 7: Convert a string to uppercase
def to_uppercase(s):
    return s.upper()

# Example
print("Uppercase String:", to_uppercase("hello world"))

# Exercise 8: Find the length of a string
def string_length(s):
    return len(s)

# Example
print("String Length:", string_length("hello world"))

# Exercise 9: Split a string into a list of words
def split_string(s):
    return s.split()

# Example
print("Split String:", split_string("hello world"))

# Exercise 10: Join a list of words into a string
def join_words(words):
    return " ".join(words)

# Example
print("Joined String:", join_words(["hello", "world"]))