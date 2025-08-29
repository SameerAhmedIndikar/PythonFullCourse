# 9_timing_decorator.py
# Practical timing decorator example

import time
import functools

def timing_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.6f} seconds to execute")
        return result
    return wrapper

@timing_decorator
def waste_time(num):
    total = 0
    for i in range(num):
        total += i
    return total

if __name__ == "__main__":
    waste_time(1000000)
