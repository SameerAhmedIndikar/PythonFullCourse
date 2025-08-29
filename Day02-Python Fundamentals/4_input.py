# User Input in Python
# The input() function allows the user to enter data during program execution
# The input is always returned as a string, so typecasting may be needed

# Basic input example
name = input("Enter your name: ")
print("Hello, " + name + "!")

# Input with typecasting to int
age = input("Enter your age: ")
age = int(age)  # Convert string input to integer
print("You are", age, "years old.")

# Input with typecasting to float
height = float(input("Enter your height in meters: "))
print("Your height is", height, "meters.")

# Using input in expressions
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sum = num1 + num2
print("Sum:", sum)

# Handling multiple inputs in one line (split and map)
numbers = input("Enter three numbers separated by space: ").split()
num1, num2, num3 = map(int, numbers)
print("Numbers entered:", num1, num2, num3)
print("Average:", (num1 + num2 + num3) / 3)

# Input validation example
while True:
    user_input = input("Enter a positive integer: ")
    if user_input.isdigit() and int(user_input) > 0:
        number = int(user_input)
        print("You entered:", number)
        break
    else:
        print("Invalid input. Please try again.")

# Using input in a program
print("\nSimple calculator")
num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Division by zero")
else:
    print("Invalid operator")
