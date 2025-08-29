# 2_classObj.py
"""
This file explains the OOP concept of Classes and Objects in Python.

Description:
- Class: A blueprint or template for creating objects. It defines attributes (data) and methods (functions) that the created objects will have.
- Object: An instance of a class. Each object can have unique attribute values.
- The __init__ method is a special constructor method used to initialize the object's attributes when it is created.
- Methods are functions defined inside a class that describe the behaviors of the objects.

This example demonstrates how to define a class, create objects, and use methods.
"""

# CLASS ATTRIBUTES

class Doctor:
    Hospital = "City Hospital"  # Class attribute

Jack = Doctor()  # Create an object of the Doctor class
Jack.Hospital
Doctor.Hospital = "State Hospital"  # Change class attribute value
print(Jack.Hospital)  # Accessing the updated class attribute through the object


# Instance Attributes
Jack.name = "Jack"  # Instance attribute
Jack.age = 30  # Instance attribute
print(Jack.name)  # Accessing instance attribute




# Self Parameter

class Doctor:
    Hospital = "City Hospital"  # Class attribute
    def getSalary(self):
        print("Salary is 1000")


# Static Method
@staticmethod  # Decorator to define a static method
def greet():
    print("Hello, I am a doctor.")



# __INIT__() CONSTRUCTOR

class Doctor:
    def __init__(self, name, age):  # Constructor method
        self.name = name  # Instance attribute
        self.age = age    # Instance attribute

    def getSalary(self):
        print("Salary is 1000")


Jack = Doctor("Jack", 30)

class Employee:
    def __init__(self,name,id):
        self.name = name
        self.id = id
        print(f"Employee name is {self.name} and the id is {self.id}")

e = Employee("Sam","Se101")
        

def greet(name=None):
    if name:
        print("Hi", name)
    else:
        print("Hi")
greet()           # Output: Hi
greet("Sameer") 

