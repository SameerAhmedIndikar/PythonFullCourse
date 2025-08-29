# 4_method_decorator.py
# Decorating instance methods, class methods, and static methods

def method_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling method {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class MyClass:
    @method_decorator
    def instance_method(self):
        print("This is an instance method")

    @classmethod
    @method_decorator
    def class_method(cls):
        print("This is a class method")

    @staticmethod
    @method_decorator
    def static_method():
        print("This is a static method")

if __name__ == "__main__":
    obj = MyClass()
    obj.instance_method()
    MyClass.class_method()
    MyClass.static_method()
