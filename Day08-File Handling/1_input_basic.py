"""
1_input_basic.py

This file explains the basic usage of input() function in Python to take user input.
"""

# Function to demonstrate basic input usage
def basic_input():
    # Taking input from the user as a string using input()
    name = input("Enter your name: ")
    # Printing a greeting message with the input name
    print("Hello, " + name + "!")

# Entry point of the script
# The following block ensures that the code inside it runs only when this file is executed directly,
# and NOT when it is imported into another Python file as a module.


if __name__ == "__main__":
    # __name__ is a special built-in variable in Python.
    # When this script is run directly, __name__ is set to "__main__".
    # So this condition becomes True, and basic_input() gets called.
    # But if this file is imported somewhere else, __name__ will be set to the file name (e.g., "1_input_basic"),
    # and this block will not run automatically — which is exactly what we want.
    basic_input()






"""
2_vending_machine_greet.py

This script works like a magical vending machine that asks for your name 
and gives you a special greeting. It only runs when someone presses the 'start' button.
"""

# This function acts like the vending machine's greeting system
def start_greeting():
    # Ask the user to type their name (like pressing a button on the machine)
    name = input("Welcome! Please enter your name: ")

    # The vending machine responds with a magical greeting
    print("✨ Hello, " + name + "! You're awesome and magical today! ✨")

# This part is like the vending machine’s main power button.
# It checks whether someone is running this file directly (like pressing the 'start' button),
# and only then does it start the greeting.
if __name__ == "__main__":
    # __name__ is like a label. If it's "__main__", it means someone ran the machine directly.
    # Only then we call the start_greeting() function.
    start_greeting()
