# *args  
# *args is a special syntax in Python that allows you to pass a variable number of non-keyword arguments to a function. It collects these arguments into a tuple.
# This is useful when you don't know in advance how many arguments will be passed to the function.


# Example 1: Using *args to accept multiple arguments
def add_numbers(*args):
    return sum(args)


print(add_numbers(1, 2, 3))  # Output: 6
print(add_numbers(1, 2, 3, 4, 5))  # Output: 15
print(add_numbers())  # Output: 0



# Example 2: Using *args with other parameters
def concatenate_strings(separator, *args):
    return separator.join(args)


print(concatenate_strings(", ", "apple", "banana", "cherry"))  # Output: apple, banana, cherry
print(concatenate_strings(" - ", "Python", "Java", "C++"))  # Output: Python - Java - C++
print(concatenate_strings(" "))  # Output: (empty string)


# **kwargs
# **kwargs is a special syntax in Python that allows you to pass a variable number of keyword arguments (key-value pairs) to a function. It collects these arguments into a dictionary. 
# This is useful when you want to handle named arguments dynamically or when you don't know in advance how many keyword arguments will be passed to the function.
# Example 1: Using **kwargs to accept multiple keyword arguments        
def print_student_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_student_info(name="Alice", age=20, major="Computer Science")
# Output:
# name: Alice
# age: 20
# major: Computer Science

print_student_info(name="Bob", age=22, major="Mathematics", university="XYZ University")