# closure_decorator.py
# Using closures to create decorators in Python

def decorator_function(original_function):
    def wrapper_function(*args, **kwargs):
        print(f"Wrapper executed before {original_function.__name__}")
        result = original_function(*args, **kwargs)
        print(f"Wrapper executed after {original_function.__name__}")
        return result
    return wrapper_function

# Usage
@decorator_function
def display():
    print("Display function ran")

display()
# Output:
# Wrapper executed before display
# Display function ran
# Wrapper executed after display
