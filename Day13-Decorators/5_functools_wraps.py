# 5_functools_wraps.py
# Using functools.wraps to preserve function metadata

import functools

def decorator_with_wraps(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@decorator_with_wraps
def example_function():
    """This is an example function."""
    print("Inside example_function")

if __name__ == "__main__":
    example_function()
    print(f"Function name: {example_function.__name__}")
    print(f"Function doc: {example_function.__doc__}")
