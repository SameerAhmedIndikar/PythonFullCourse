  # Higher-Order Functions in Python
# Higher-order functions are functions that can take other functions as arguments or return functions as results.
# They are useful for creating abstractions and reusable code.


# This is the chef who makes toast from bread 🍞
def make_toast(item):
    return f" Here is your Toasted {item}"

# This is the kitchen helper — gives the ingredient to the chef 👨‍🍳
# This is higher-order function because it takes another function as an argument
# and returns the result of that function.
# It can be used to pass different functions to the kitchen helper.
def kitchen(helper_chef, ingredient):
    return helper_chef(ingredient)


# Here's the ingredient: a slice of bread
item = input("What do you want to toast? (e.g., bread, bagel, etc.): ")

# Let the kitchen helper give the bread to the toast chef
result = kitchen(make_toast, item)

# Show the final snack
print(result)  # Output: Here is your Toasted <item>


# # Example 1: Function that takes another function as an argument
# def apply_function(func, value):
#     return func(value)
#     return func(value)

# def square(x):
#     return x * x

# result = apply_function(square, 5)
# print(result)  # Output: 25

# # Example 2: Function that returns another function
# def make_multiplier(multiplier):
#     def multiply(x):
#         return x * multiplier
#     return multiply

# times3 = make_multiplier(3)
# print(times3(10))  # Output: 30

# times5 = make_multiplier(5)
# print(times5(10))  # Output: 50

# # Using built-in higher-order functions: map(), filter(), reduce()

# # map() applies a function to all items in an iterable
# numbers = [1, 2, 3, 4, 5]
# squared = list(map(lambda x: x**2, numbers))
# print(squared)  # Output: [1, 4, 9, 16, 25]

# # filter() filters items in an iterable based on a function that returns True or False
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# print(even_numbers)  # Output: [2, 4]

# # reduce() applies a rolling computation to sequential pairs of values in a list
# from functools import reduce
# product = reduce(lambda x, y: x * y, numbers)
# print(product)  # Output: 120
