# DunderMethods.py
# """
# This file explains the concept of Dunder Methods (Double Underscore Methods) in Python.
# Dunder methods are special methods in Python classes that are surrounded by double underscores on either side.
# They allow you to define the behavior of your objects for built-in operations like addition, subtraction, string representation, etc.


# Dunder methods are also known as magic methods or special methods.
# They are not meant to be called directly but are invoked by Python's built-in functions and operators.
#
# This example demonstrates how to define and use dunder methods in a class.
# """

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person(Name: {self.name}, Age: {self.age})"


    def __add__(self, other):
        if isinstance(other, Person):
            return Person(self.name + " & " + other.name, self.age + other.age)
        return NotImplemented
    
    
    def __eq__(self, other):
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return NotImplemented
    

p = Person("Sameer", 25)
print(p)  # Output: Person(Name: Sameer, Age: 25)

p2 = Person("John", 30)
print(p2)  # Output: Person(Name: John, Age: 30)

p3 = p + p2
print(p3)  # Output: Person(Name: Sameer & John, Age: 55)

print(p == p2)  # Output: False
p4 = Person("Sameer", 25)
print(p == p4)  # Output: True
