# Slicing in Strings
# Slicing allows you to extract a portion of a string by specifying a start index, an end index, and an optional step. The syntax for slicing is `string[start:end:step]`.


# # Example string
string = "Hello, World!"


# # Slicing the string
# # 1. Basic slicing
# print(string[0:5])  # Output: Hello (characters from index 0 to 4)
# print(string[7:])  # Output: World! (characters from index 7 to the end)
# print(string[:5])  # Output: Hello (characters from the beginning to index 4)
# print(string[7:12])  # Output: World (characters from index 7 to 11)

# # # 2. Slicing with negative indices
# print(string[-6:-1])  # Output: World (characters from index -6 to -2)
# print(string[-12:])  # Output: Hello, World! (characters from index -12 to the end)
# print(string[:-7])  # Output: Hello (characters from the beginning to index -8)
# print(string[-12:-7])  # Output: Hello (characters from index -12 to -8)


# # # 3. Slicing with step(positive)
# print(string[::])   # Output: Hello, World! (entire string)
# print(string[::2])
# print(string[:1:])
# print(string[2::])
# print(string[2::2])
# print(string[2:2:])
# print(string[:2:2]) 
# print(string[2:2:2])        


# print(string[1:10:2])  # Output: el o (characters from index 1 to 9, every second character)


# # # 4. Slicing with step(negative)
print(string[::-1])  # Output: !dlroW ,olleH (reversed string) each=1 step
print(string[10:5:-1])  # Output: oW , (characters from index 10 to 6 in reverse order)


