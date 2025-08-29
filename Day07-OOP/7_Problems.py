# 7_Problems.py
"""
This file contains ten simple Python OOP problems with their respective solutions.
"""

# Problem 1: Create a class Person with attributes name and age. Create an object and print the attributes.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = Person("John", 25)
print(person1.name, person1.age)  # Output: John 25

# Problem 2: Create a class Rectangle with methods to calculate area and perimeter.
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 3)
print(rect.area())      # Output: 15
print(rect.perimeter()) # Output: 16

# Problem 3: Create a class Circle with a method to calculate the circumference.
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def circumference(self):
        return 2 * math.pi * self.radius

circle = Circle(4)
print(round(circle.circumference(), 2))  # Output: 25.13

# Problem 4: Create a class Employee with a method to display employee details.
class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def display(self):
        print(f"Employee ID: {self.emp_id}, Name: {self.name}")

emp = Employee(101, "Alice")
emp.display()  # Output: Employee ID: 101, Name: Alice

# Problem 5: Create a class BankAccount with deposit and withdraw methods.
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")

account = BankAccount(1000)
account.deposit(500)
account.withdraw(300)
print(account.balance)  # Output: 1200

# Problem 6: Create a class Student with a method to calculate the average of marks.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks  # list of marks

    def average(self):
        return sum(self.marks) / len(self.marks)

student = Student("Bob", [80, 90, 85])
print(student.average())  # Output: 85.0

# Problem 7: Create a class Vehicle with a method to display vehicle type. Inherit Car and Bike classes.
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

    def display_type(self):
        print(f"Vehicle type: {self.vehicle_type}")

class Car(Vehicle):
    pass

class Bike(Vehicle):
    pass

car = Car("Car")
bike = Bike("Bike")
car.display_type()  # Output: Vehicle type: Car
bike.display_type() # Output: Vehicle type: Bike

# Problem 8: Create a class Shape with an abstract method area. Implement in Rectangle and Circle.
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2

rect = Rectangle(4, 5)
circle = Circle(3)
print(rect.area())    # Output: 20
print(round(circle.area(), 2))  # Output: 28.27

# Problem 9: Create a class Calculator with methods add, subtract, multiply, divide.
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"

calc = Calculator()
print(calc.add(5, 3))       # Output: 8
print(calc.subtract(5, 3))  # Output: 2
print(calc.multiply(5, 3))  # Output: 15
print(calc.divide(5, 0))    # Output: Cannot divide by zero

# Problem 10: Create a class Person with a method greet. Override greet in Student subclass.
class Person:
    def greet(self):
        print("Hello!")

class Student(Person):
    def greet(self):
        print("Hello, I am a student.")

p = Person()
s = Student()
p.greet()  # Output: Hello!
s.greet()  # Output: Hello, I am a student.
