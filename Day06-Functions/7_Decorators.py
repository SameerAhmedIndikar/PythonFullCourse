# Decorators in Python
# Decorators are functions that modify the behavior of other functions or methods.
# They allow you to wrap another function to extend its behavior without modifying it.

# Basic decorator example
def my_decorator(func):
    def wrapper():
        print("Before the function call")
        func()
        print("After the function call")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Before the function call
# Hello!
# After the function call

# Decorator with arguments
def repeat(num_times):
    def decorator_repeat(func):
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                func(*args, **kwargs)
        return wrapper
    return decorator_repeat

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
# Output:
# Hello, Alice!
# Hello, Alice!
# Hello, Alice!

# Using functools.wraps to preserve metadata
import functools

def decorator_with_wraps(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Before call")
        result = func(*args, **kwargs)
        print("After call")
        return result
    return wrapper

@decorator_with_wraps
def add(a, b):
    """Add two numbers."""
    return a + b

print(add(5, 3))
print(add.__name__)  # Output: add
print(add.__doc__)   # Output: Add two numbers.
