# 8_chaining_decorators.py
# Chaining multiple decorators on a function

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
def greet(name):
    print(f"Hello {name}")

if __name__ == "__main__":
    greet("Alice")
