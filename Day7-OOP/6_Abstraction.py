# 6_Abstraction.py
"""
This file explains the OOP concept of Abstraction in Python.

Description:
- Abstraction means hiding the complex implementation details and showing only the necessary features of an object.
- It helps reduce complexity and increase efficiency.
- In Python, abstraction can be achieved using abstract base classes (ABC) and the abc module.
- Abstract classes cannot be instantiated and require subclasses to implement abstract methods.

This example demonstrates abstraction using the abc module.
"""

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

    def stop_engine(self):
        print("Car engine stopped.")

class Motorcycle(Vehicle):
    def start_engine(self):
        print("Motorcycle engine started.")

    def stop_engine(self):
        print("Motorcycle engine stopped.")

# Usage
car = Car()
motorcycle = Motorcycle()

car.start_engine()        # Output: Car engine started.
car.stop_engine()         # Output: Car engine stopped.
motorcycle.start_engine() # Output: Motorcycle engine started.
motorcycle.stop_engine()  # Output: Motorcycle engine stopped.
