# 1_intro.py
# Introduction to decorators in Python

def simple_decorator(func):
    def wrapper():
        print("Before the function call")
        func()
        print("After the function call")
    return wrapper

@simple_decorator
def say_hello():
    print("Hello!")

if __name__ == "__main__":
    say_hello()
