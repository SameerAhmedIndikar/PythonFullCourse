# closure_with_mutable.py
# Closure example demonstrating behavior with mutable objects

def outer_function():
    items = []

    def inner_function(item):
        # inner_function modifies the mutable list 'items'
        items.append(item)
        print(f"Current items: {items}")

    return inner_function

# Usage
add_item = outer_function()
add_item("apple")   # Output: Current items: ['apple']
add_item("banana")  # Output: Current items: ['apple', 'banana']
