# 3_class_decorator.py
# Example of a class decorator

class DecoratorClass:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print("Before the function call (class decorator)")
        result = self.func(*args, **kwargs)
        print("After the function call (class decorator)")
        return result

@DecoratorClass
def say_hello():
    print("Hello from class decorator!")

if __name__ == "__main__":
    say_hello()
