# basic_closure.py
# Example of a basic closure in Python

def outer_function(msg):
    message = msg  # This is a free variable

    def inner_function():
        # inner_function is a closure that remembers the value of message
        print(message)

    return inner_function

# Usage
closure_func = outer_function("Hello from closure!")
closure_func()  # Output: Hello from closure!
