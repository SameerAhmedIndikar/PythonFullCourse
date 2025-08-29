# String: Sequence of characters

# # Different ways to create a string
# # 1. Using single quotes
string1 = ' "Hello, World!" '
print(string1)  # Output: Hello, World!

# # 2. Using double quotes
# string2 = "Hello, World!"
# print(string2)  # Output: Hello, World!


# # 3. Using triple quotes (for multi-line strings)
# string3 = '''Hello,
# World! This is a multi-line string. It can span multiple lines. '''
# print(string3)  # Output: Hello, World! This is a multi-line string. It can span multiple lines.


# # # 4. Using the str() function
# string4 = str(12345)  #TypeCasting: int to string
# print(string4)  # Output: 12345

# # # 5. Using string concatenation
# string5 = 'Hello, ' + 'World!'  # Concatenate two strings
# print(string5)  # Output: Hello, World!


# # # 6. Using string formatting (f-strings)
# name = 'John'
# age = 30

# string6 = f'My name is {name} and I am {age} years old.'  # Using f-strings for formatting
# print(string6)  # Output: My name is John and I am 30 years old.


# # # 7. Using the join() method
# string7 = ' '.join(['Hello', 'World!'])  # Join a list of strings with a space
# print(string7)  # Output: Hello World!


# # # 8. Using the format() method
# string8 = 'My name is {} and I am {} years old.'.format(name, age)  # Using format() for formatting
# print(string8)  # Output: My name is John and I am 30 years old.

# # ...AND SO ON....

#----------------------------------------------------------------
#  Checking Type of a String
# In Python, everything is an object — strings, numbers, lists, etc. So it’s often helpful (and necessary!) to check what type of data you're working with, especially when you’re dealing with user inputs, API data, or dynamic values.
# # 1. Using type() function
text = "Hello, World!"
print(type(text))  # Output: <class 'str'>

# # 2. Using isinstance() function
print(isinstance(text, str))  # Output: True


