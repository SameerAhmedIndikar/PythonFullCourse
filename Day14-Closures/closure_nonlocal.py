# closure_nonlocal.py
# Closure example demonstrating the use of nonlocal keyword

def outer_function():
    count = 0

    def inner_function():
        nonlocal count
        count += 1
        print(f"Count is {count}")

    return inner_function

# Usage
counter = outer_function()
counter()  # Output: Count is 1
counter()  # Output: Count is 2
counter()  # Output: Count is 3
