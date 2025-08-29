# 5_Polymorphism.py
"""
This file explains the OOP concept of Polymorphism in Python.

Description:
- Polymorphism means "many forms" and allows methods to do different things based on the object calling them.
- It enables the same interface to be used for different underlying forms (data types).
- In Python, polymorphism is often achieved through method overriding and duck typing.
- This example demonstrates polymorphism using method overriding in inheritance.

"""

class Bird:
    def fly(self):
        print("Flying in the sky.")

class Airplane:
    def fly(self):
        print("Flying through the clouds.")

def let_it_fly(flying_object):
    flying_object.fly()

# Usage
bird = Bird()
plane = Airplane()

let_it_fly(bird)   # Output: Flying in the sky.
let_it_fly(plane)  # Output: Flying through the clouds.
