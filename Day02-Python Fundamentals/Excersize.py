# Python Fundamentals - Exercise Questions
# Covering concepts from Variables, Data Types, Operators & Expressions, and Input

# Question 1: Variable Declaration and Basic Operations
# Create variables to store your name, age, and height. Print them in a formatted string.
print("=== Question 1 ===")
name = "John Doe"
age = 25
height = 1.75
print(f"My name is {name}, I am {age} years old, and {height} meters tall.")

# Question 2: Data Type Conversion
# Take a string "123" and convert it to integer, then add 100 to it.
print("\n=== Question 2 ===")
num_str = "123"
num_int = int(num_str)
result = num_int + 100
print(f"Original: {num_str}, Converted: {num_int}, Result: {result}")

# Question 3: Arithmetic Operations
# Calculate the area and circumference of a circle with radius 7
print("\n=== Question 3 ===")
radius = 7
pi = 3.14159
area = pi * radius ** 2
circumference = 2 * pi * radius
print(f"Circle with radius {radius}:")
print(f"Area: {area:.2f}")
print(f"Circumference: {circumference:.2f}")

# Question 4: Comparison and Logical Operators
# Check if a number is between 10 and 20 (inclusive)
print("\n=== Question 4 ===")
number = 15
is_in_range = number >= 10 and number <= 20
print(f"Is {number} between 10 and 20? {is_in_range}")

# Question 5: String Operations
# Create a program that takes first and last name as input and creates a username
print("\n=== Question 5 ===")
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
username = (first_name[0] + last_name).lower()
print(f"Your username is: {username}")

# Question 6: List Operations
# Create a list of numbers and perform various operations
print("\n=== Question 6 ===")
numbers = [5, 2, 8, 1, 9, 3]
print("Original list:", numbers)
numbers.sort()
print("Sorted list:", numbers)
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))

# Question 7: Dictionary Operations
# Create a student dictionary and access/modify values
print("\n=== Question 7 ===")
student = {
    "name": "Alice",
    "age": 20,
    "courses": ["Math", "Science", "English"],
    "grades": {"Math": 85, "Science": 92, "English": 88}
}
print("Student:", student)
print("Name:", student["name"])
print("Math grade:", student["grades"]["Math"])
student["age"] = 21
print("Updated age:", student["age"])

# Question 8: Complex Expression
# Calculate BMI using weight and height inputs
print("\n=== Question 8 ===")
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")

# Question 9: Input Validation
# Create a program that only accepts numbers between 1-100
print("\n=== Question 9 ===")
while True:
    try:
        user_num = int(input("Enter a number between 1-100: "))
        if 1 <= user_num <= 100:
            print(f"Valid number: {user_num}")
            break
        else:
            print("Number out of range. Try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# Question 10: Comprehensive Program
# Create a simple calculator that handles basic operations
print("\n=== Question 10 ===")
print("Simple Calculator")
print("Operations: +, -, *, /")

num1 = float(input("Enter first number: "))
operation = input("Enter operation: ")
num2 = float(input("Enter second number: "))

if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero")
else:
    print("Invalid operation")

# Bonus: Advanced Exercise
print("\n=== Bonus Exercise ===")
# Create a program that converts temperature between Celsius and Fahrenheit
choice = input("Convert to (C)elsius or (F)ahrenheit? ").upper()

if choice == "C":
    f_temp = float(input("Enter temperature in Fahrenheit: "))
    c_temp = (f_temp - 32) * 5/9
    print(f"{f_temp}°F = {c_temp:.2f}°C")
elif choice == "F":
    c_temp = float(input("Enter temperature in Celsius: "))
    f_temp = (c_temp * 9/5) + 32
    print(f"{c_temp}°C = {f_temp:.2f}°F")
else:
    print("Invalid choice")
