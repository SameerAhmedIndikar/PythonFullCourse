#input : In python, input() is a built-in function that allows the user to take input from the console. The input is always returned as a string.
#  The syntax for the input() function is:
#  input(prompt)
#  where prompt is an optional string that is displayed to the user before taking input.
#  The prompt can be used to provide instructions or context for the input being requested.
#  For example: 

#  name = input("Enter your name: ")
#  print("Hello, " + name + "!")    
#  This code will prompt the user to enter their name and then print a greeting message using the entered name.
#  The input() function can also be used to take numerical input, but it will still be returned as a string.


# ---------------------------------------------------------------------------
#  To convert the input to a different data type, you can use typecasting functions like int() or float().but lets understand why we use it:
#  For example:

# a=input("Enter a number: ")
# b=input("Enter another number: ")
# c=a+b # This will concatenate the two strings instead of adding them as numbers.
# print(c) # This will print the concatenated string.


# ----------------------------------------------------------------------------
# # To fix this, you can convert the input to integers or floats before performing the addition:
# a = int(input("Enter a number: "))    
# b = int(input("Enter another number: "))
# c = a + b # This will add the two numbers correctly.
# print(c) # This will print the sum of the two numbers.


# ---------------------------------------------------------------------------
# You can also take multiple inputs in a single line using the input() function by separating the inputs with a space or a comma.

# For example:          
# a, b = input("Enter two numbers separated by a space: ").split()
# This will take two numbers as input and assign them to variables a and b. 
# You can then convert them to integers or floats as needed.

# For example:
# a, b = map(int, input("Enter two numbers separated by a space: ").split())
# This will take two numbers as input, convert them to integ ers, and assign them to variables a and b.


# ---------------------------------------------------------------------------
# For Hidden Password:
import getpass    
password = getpass.getpass("Enter your password: ")
print("Your password is: " + password)
# This will prompt the user to enter their password without displaying it on the console.   
# The getpass module is used to securely handle password input in Python.
# It provides a way to read a password from the user without echoing it back to the console.
# This is useful for security reasons, as it prevents someone from seeing the password as it is typed.

