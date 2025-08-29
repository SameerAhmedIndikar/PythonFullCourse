# 1_Intro.py
"""
Introduction to Object-Oriented Programming (OOP) in Python

Description:
Object-Oriented Programming (OOP) is a programming paradigm based on the concept of "objects", which can contain data and code: data in the form of fields (attributes or properties), and code in the form of procedures (methods).

Key Principles of OOP:
1. Encapsulation: Bundling data and methods that operate on the data within one unit (class).
2. Inheritance: Mechanism to create a new class using details of an existing class.
3. Polymorphism: Ability to use a common interface for multiple forms (data types).
4. Abstraction: Hiding complex implementation details and showing only the necessary features.

Benefits of OOP:
- Modularity
- Reusability
- Scalability
- Maintainability

Example: Defining a simple class and creating an object
"""

class Dog:
    def __init__(self, name, age):
        self.name = name  # attribute
        self.age = age    # attribute

    def bark(self):
        print(f"{self.name} says Woof!")

# Creating an object of Dog class
dog1 = Dog("Buddy", 3)
dog1.bark()  # Output: Buddy says Woof!

"""
This simple example shows how to define a class with attributes and methods, and how to create an object (instance) of that class.
"""
