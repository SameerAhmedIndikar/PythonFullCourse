# closure_with_parameters.py
# Closure example with parameters passed to the inner function

def outer_function(msg):
    def inner_function(name):
        # inner_function uses both the free variable msg and parameter name
        print(f"{msg}, {name}!")
    return inner_function

# Usage
greet = outer_function("Hello")
greet("Alice")  # Output: Hello, Alice!
greet("Bob")    # Output: Hello, Bob!
