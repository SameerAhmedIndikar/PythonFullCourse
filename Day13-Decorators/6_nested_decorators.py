# 6_nested_decorators.py
# Example of nested decorators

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
def say_hello():
    print("Hello from nested decorators!")

if __name__ == "__main__":
    say_hello()
