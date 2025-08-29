# Operators and Expressions
# Operators are special symbols that perform operations on variables and values.
# Expressions are combinations of variables, values, and operators that evaluate to a single value.
# Python supports various types of operators, including:
# - Arithmetic operators: +, -, *, /, //, %, **
# - Comparison operators: ==, !=, >, <, >=, <=
# - Logical operators: and, or, not
# - Assignment operators: =, +=, -=, *=, /=, //=, %=, **=
# - Identity operators: is, is not
# - Membership operators: in, not in
# - Bitwise operators: &, |, ^, ~, <<, >>




# -------------------------------------------------------------------------------
# Arithmetic operators
# Arithmetic operators are used to perform mathematical operations on numeric values.
# The basic arithmetic operators in Python are:
# - Addition (+): adds two numbers together
# - Subtraction (-): subtracts one number from another
# - Multiplication (*): multiplies two numbers together
# - Division (/): divides one number by another
# - Floor division (//): divides one number by another and rounds down to the nearest integer
# - Modulus (%): returns the remainder of a division operation
# - Exponentiation (**): raises one number to the power of another

# Example:      
# a = 5
# b = 3

# print(a + b) # 8
# print(a - b) # 2
# print(a * b) # 15
# print(a / b) # 1.6666666666666667
# print(a // b) # 1
# print(a % b) # 2
# print(a ** b) # 125



# ---------------------------------------------------------------------------
# Comparison operators
# Comparison operators are used to compare two values and return a boolean result (True or False).
# The basic comparison operators in Python are:
# - Equal to (==): checks if two values are equal
# - Not equal to (!=): checks if two values are not equal
# - Greater than (>): checks if one value is greater than another
# - Less than (<): checks if one value is less than another
# - Greater than or equal to (>=): checks if one value is greater than or equal to another
# - Less than or equal to (<=): checks if one value is less than or equal to another

# Example:
# a = 5
# b = 3

# print(a == b) # False
# print(a != b) # True
# print(a > b) # True
# print(a < b) # False
# print(a >= b) # True
# print(a <= b) # False
# print(a == 5) # True
# print(b == 3) # True


# ---------------------------------------------------------------------------
# Logical operators 
# Logical operators are used to combine multiple boolean expressions and return a boolean result.
# The basic logical operators in Python are:
# - And (and): returns True if both expressions are True
# - Or (or): returns True if at least one expression is True
# - Not (not): returns True if the expression is False, and False if the expression is True

# Example:
# a = True
# b = False

# print(a and b) # False
# print(a or b) # True  
# print(not a) # False
# print(not b) # True


# ---------------------------------------------------------------------------
# Assignment operators
# Assignment operators are used to assign values to variables.
# The basic assignment operators in Python are:
# - Assignment (=): assigns a value to a variable
# - Add and assign (+=): adds a value to a variable and assigns the result to the variable
# - Subtract and assign (-=): subtracts a value from a variable and assigns the result to the variable

# - Multiply and assign (*=): multiplies a variable by a value and assigns the result to the variable
# - Divide and assign (/=): divides a variable by a value and assigns the result to the variable
# - Floor divide and assign (//=): floor divides a variable by a value and assigns the result to the variable
# - Modulus and assign (%=): takes the modulus of a variable by a value and assigns the result to the variable  
# - Exponentiate and assign (**=): raises a variable to the power of a value and assigns the result to the variable

# Example:
a = 5
b = 3
a += b # a = a + b
print(a) # 8
# a -= b # a = a - b
# print(a) # 5
# a *= b # a = a * b
# print(a) # 15
# a /= b # a = a / b
# print(a) # 5.0
# a //= b # a = a // b
# print(a) # 1.0
# a %= b # a = a % b
# print(a) # 1.0
# a **= b # a = a ** b
# print(a) # 1.0


# ---------------------------------------------------------------------------
# Identity operators
# Identity operators are used to compare the memory locations of two objects.
# The basic identity operators in Python are:
# - Is (is): returns True if two objects are the same object in memory
# - Is not (is not): returns True if two objects are not the same object in memory

# Example:
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a is b) # True (a and b point to the same object in memory)
print(a is c) # False (a and c point to different objects in memory)
print(a is not c) # True (a and c point to different objects in memory)
print(a is not b) # False (a and b point to the same object in memory




# ---------------------------------------------------------------------------
# Membership operators  
# Membership operators are used to check if a value is present in a sequence (like a list, tuple, or string).
# The basic membership operators in Python are:
# - In (in): returns True if a value is present in a sequence  

# - Not in (not in): returns True if a value is not present in a sequence



# Example:
a = [1, 2, 3, 4, 5]   # list
b = 3 # value to check
c = 6 # value to check        

print(b in a) # True (3 is in the list a)
print(c in a) # False (6 is not in the list a)
print(b not in a) # False (3 is in the list a)
print(c not in a) # True (6 is not in the list a)



# ---------------------------------------------------------------------------
# Bitwise operators  
# # Bitwise operators are used to perform operations on binary numbers at the bit level.
# The basic bitwise operators in Python are:
# - Bitwise AND (&): performs a bitwise AND operation on two numbers
# - Bitwise OR (|): performs a bitwise OR operation on two numbers
# - Bitwise XOR (^): performs a bitwise XOR operation on two numbers
# - Bitwise NOT (~): performs a bitwise NOT operation on a number
# - Left shift (<<): shifts the bits of a number to the left by a specified number of positions
# - Right shift (>>): shifts the bits of a number to the right by a specified number of positions


# Example:
# a = 5 # 0101 in binary
# b = 3 # 0011 in binary
# print(a & b) # 1 (0001 in binary)
# print(a | b) # 7 (0111 in binary)
# print(a ^ b) # 6 (0110 in binary)
# print(~a) # -6 (inverts all bits)
# print(a << 1) # 10 (1010 in binary)  
