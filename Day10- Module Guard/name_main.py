import os
import datetime
import random

def show_current_directory():
    print("Current Directory:", os.getcwd())

print("H1")

def show_current_date():
    print("Current Date and Time:", datetime.datetime.now())

print("H2")

def random_number():
    print("Random number between 1 and 10:", random.randint(1, 10))

print("H3")

if __name__ == "__main__":
    show_current_directory()
    show_current_date()
    random_number()
