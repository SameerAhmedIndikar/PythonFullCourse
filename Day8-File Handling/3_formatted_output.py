"""
3_formatted_output.py

This file demonstrates different ways to format output in Python, including f-strings, str.format(), and % formatting.
"""

def formatted_output():
    # Define variables for name and age to be used in formatted output examples.
    name = "Alice"
    age = 30

    # Using f-strings (available in Python 3.6 and later)
    # Expressions inside curly braces {} are evaluated and inserted into the string.
    print(f"My name is {name} and I am {age} years old.")

    # Using str.format() method
    # Placeholders {} are replaced by the arguments passed to format() in order.
    print("My name is {} and I am {} years old.".format(name, age))

    # Using % formatting (older style)
    # %s is a placeholder for string, %d for integer.
    # Values are passed as a tuple after the % operator.
    print("My name is %s and I am %d years old." % (name, age))

if __name__ == "__main__":
    # Call the formatted_output function to display the formatted strings.
    formatted_output()
