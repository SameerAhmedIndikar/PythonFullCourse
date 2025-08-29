# 10_logging_decorator.py
# Practical logging decorator example

import functools
import logging

logging.basicConfig(level=logging.INFO)

def logging_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Calling function {func.__name__} with args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"Function {func.__name__} returned {result}")
        return result
    return wrapper

@logging_decorator
def add(a, b):
    return a + b

if __name__ == "__main__":
    add(5, 7)
