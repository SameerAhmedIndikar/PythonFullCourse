# Demonstrating the immutability of strings in Python

# Strings are immutable, meaning their content cannot be changed after creation.
original_string = "Hello, World!"

# Attempting to change a character in the string will result in an error
try:
    original_string[7] = 'w'
except TypeError as e:
    print(f"Error: {e}")

# To modify a string, you need to create a new one
modified_string = original_string[:7] + 'M' + original_string[8:]
print("Original String:", original_string)
print("Modified String:", modified_string)

# This demonstrates that the original string remains unchanged


# 📌 Why Are Strings Immutable?
# Performance: Immutable objects can be optimized better by Python internally.

# Security: Reduces unexpected behavior from accidental changes.

# Hashing: Strings can be used as keys in dictionaries because they don’t change.
