# String Methods in Python

# Example string
text = "  Hello, Python World!  "

# 1. strip() - Removes leading and trailing whitespaces
print(text.strip())

# 2. lower() - Converts all characters to lowercase
print(text.lower())

# 3. upper() - Converts all characters to uppercase
print(text.upper())

# 4. replace() - Replaces a substring with another substring
print(text.replace("Python", "Programming"))

# 5. split() - Splits the string into a list based on a delimiter
print(text.split(","))

# 6. join() - Joins elements of a list into a single string
words = ["Python", "is", "fun"]
print(" ".join(words))

# 7. find() - Finds the first occurrence of a substring
print(text.find("Python"))

# 8. count() - Counts occurrences of a substring
print(text.count("o"))

# 9. startswith() - Checks if the string starts with a specific substring
print(text.startswith("  Hello"))

# 10. endswith() - Checks if the string ends with a specific substring
print(text.endswith("World!  "))

# 11. isalpha() - Checks if all characters are alphabetic
print("Python".isalpha())

# 12. isdigit() - Checks if all characters are digits
print("12345".isdigit())

# 13. isalnum() - Checks if all characters are alphanumeric
print("Python123".isalnum())

# 14. capitalize() - Capitalizes the first character of the string
print(text.strip().capitalize())

# 15. title() - Converts the first character of each word to uppercase
print(text.strip().title())