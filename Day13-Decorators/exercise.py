# exercise.py
# 10 questions on Python decorators with answer code

# 1. Basic decorator
# Q: Create a decorator that prints "Start" before and "End" after a function call.
def basic_decorator(func):
    def wrapper():
        print("Start")
        func()
        print("End")
    return wrapper

@basic_decorator
def greet():
    print("Hello!")

# 2. Decorator with parameters
# Q: Create a decorator that repeats a function call n times.
def repeat(num_times):
    def decorator_repeat(func):
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator_repeat

@repeat(3)
def say_hello(name):
    print(f"Hello {name}")

# 3. Class decorator
# Q: Create a class decorator that prints messages before and after a function call.
class ClassDecorator:
    def __init__(self, func):
        self.func = func
    def __call__(self, *args, **kwargs):
        print("Before call")
        result = self.func(*args, **kwargs)
        print("After call")
        return result

@ClassDecorator
def welcome():
    print("Welcome!")

# 4. Method decorator
# Q: Create a decorator that logs method calls.
def log_method(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class MyClass:
    @log_method
    def instance_method(self):
        print("Instance method")

    @classmethod
    @log_method
    def class_method(cls):
        print("Class method")

    @staticmethod
    @log_method
    def static_method():
        print("Static method")

# 5. functools.wraps
# Q: Create a decorator that preserves function metadata.
import functools
def preserve_metadata(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@preserve_metadata
def example():
    """Example function"""
    print("Example")

# 6. Nested decorators
# Q: Create two decorators and apply them nested on a function.
def decorator_one(func):
    def wrapper(*args, **kwargs):
        print("Decorator One - Before")
        result = func(*args, **kwargs)
        print("Decorator One - After")
        return result
    return wrapper

def decorator_two(func):
    def wrapper(*args, **kwargs):
        print("Decorator Two - Before")
        result = func(*args, **kwargs)
        print("Decorator Two - After")
        return result
    return wrapper

@decorator_one
@decorator_two
def nested():
    print("Nested decorators")

# 7. Property decorator
# Q: Create a class with a property that has getter, setter, and deleter.
class Temperature:
    def __init__(self, temp=0):
        self._temp = temp

    @property
    def temp(self):
        print("Getting temperature")
        return self._temp

    @temp.setter
    def temp(self, value):
        if value < -273.15:
            raise ValueError("Temperature below -273.15 not possible")
        print("Setting temperature")
        self._temp = value

    @temp.deleter
    def temp(self):
        print("Deleting temperature")
        del self._temp

# 8. Chaining decorators
# Q: Create two decorators and chain them on a function.
def decorator_a(func):
    def wrapper(*args, **kwargs):
        print("Decorator A - Before")
        result = func(*args, **kwargs)
        print("Decorator A - After")
        return result
    return wrapper

def decorator_b(func):
    def wrapper(*args, **kwargs):
        print("Decorator B - Before")
        result = func(*args, **kwargs)
        print("Decorator B - After")
        return result
    return wrapper

@decorator_a
@decorator_b
def chained(name):
    print(f"Hello {name}")

# 9. Timing decorator
# Q: Create a decorator that measures execution time.
import time
def timing(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper

@timing
def waste_time(num):
    total = 0
    for i in range(num):
        total += i
    return total

# 10. Memoization decorator
# Q: Create a memoization decorator for a recursive function.
def memoize(func):
    cache = {}
    def wrapper(*args):
        if args in cache:
            print(f"Using cached result for {args}")
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    return wrapper

@memoize
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

if __name__ == "__main__":
    greet()
    say_hello("Alice")
    welcome()
    obj = MyClass()
    obj.instance_method()
    MyClass.class_method()
    MyClass.static_method()
    example()
    nested()
    t = Temperature()
    t.temp = 25
    print(t.temp)
    del t.temp
    chained("Bob")
    waste_time(100000)
    print(f"fib(10) = {fib(10)}")
