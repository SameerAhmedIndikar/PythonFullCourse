# User Defined Functions
# User-defined functions are functions that are defined by the user to perform specific tasks.
# They help to organize code, make it reusable, and improve readability.

# Defining a simple function
def greet():
    print("Hello, welcome to Python functions!")

# Calling the function
greet()

# Function with parameters
def greet_person(name,rollno):
    print(f"Hello, {name}! Welcome to KLE College and your rollno is {rollno}")

# Call a function
greet_person("Alice",21)

# Function with return value
def add(a, b):
    return a + b

result = add(5, 3)
print(f"Sum: {result}")

# Function with default parameter value
def power(base, exponent=2):
    return base ** exponent

print(power(4))       # 4^2 = 16
print(power(2, 3))    # 2^3 = 8

# Function with variable number of arguments (*args)
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sum_all(1, 2, 3, 4, 5))

# Function with keyword arguments (**kwargs)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="New York")

# Nested functions
def outer_function(text):
    def inner_function():
        print(text)
    inner_function()

outer_function("Hello from nested function!")

# Docstrings in functions
def multiply(a, b):
    """
    Multiply two numbers and return the result.
    """
    return a * b

print(multiply(4, 5))
print(multiply.__doc__)
