# 4_Inheritance.py
"""
This file explains the OOP concept of Inheritance in Python.

Description:
- Inheritance allows a class (child or subclass) to inherit attributes and methods from another class (parent or superclass).
- It promotes code reuse and establishes a relationship between classes.
- The child class can override or extend the functionality of the parent class.
- Python supports single and multiple inheritance.

This example demonstrates single inheritance and method overriding.
"""

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks.")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} meows.")

# Usage
dog = Dog("Buddy")
cat = Cat("Whiskers")

dog.speak()  # Output: Buddy barks.
cat.speak()  # Output: Whiskers meows.

# Types of inhenritance
# 1. Single Inheritance: A child class inherits from one parent class.  
# 2. Multiple Inheritance: A child class inherits from multiple parent classes.
# 3. Multilevel Inheritance: A child class inherits from a parent class, which in turn inherits from another parent class.
# 4. Hierarchical Inheritance: Multiple child classes inherit from a single parent class.


# 1.Single Inheritance
# Sinlge inheritance is a type of inheritance in which a child class inherits from only one parent class. This means that the child class can access the attributes and methods of the parent class, but not from any other classes. Single inheritance is a simple and straightforward way to create a new class based on an existing class.
class Parent:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, I am {self.name}.")


class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call the constructor of the Parent class
        self.age = age

    def introduce(self):
        print(f"I am {self.name}, and I am {self.age} years old.")



# Usage
parent = Parent("Alice")
child = Child("Bob", 10)


parent.greet()  # Output: Hello, I am Alice.
child.greet()   # Output: Hello, I am Bob.
child.introduce()  # Output: I am Bob, and I am 10 years old.


# 2. Multiple Inheritance
# Multiple inheritance is a type of inheritance in which a child class inherits from multiple parent classes. This means that the child class can access the attributes and methods of all the parent classes. Multiple inheritance can be useful when you want to combine the functionality of multiple classes into a single class.
class Father:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(f"{self.name} is working.")


class Mother:
    def __init__(self, name):
        self.name = name

    def cook(self):
        print(f"{self.name} is cooking.")


class Child(Father, Mother):
    def __init__(self, name, age):
        Father.__init__(self, name)  # Call the constructor of the Father class
        Mother.__init__(self, name)  # Call the constructor of the Mother class
        self.age = age

    def play(self):
        print(f"{self.name} is playing.")



# Usage
father = Father("John")
mother = Mother("Jane")
child = Child("Jack", 5)


father.work()  # Output: John is working.
mother.cook()  # Output: Jane is cooking.
child.play()   # Output: Jack is playing.

child.work()  # Output: Jack is working.
child.cook()  # Output: Jack is cooking.


# 3. Multilevel Inheritance
# Multilevel inheritance is a type of inheritance in which a child class inherits from a parent class, which in turn inherits from another parent class. This means that the child class can access the attributes and methods of both the parent class and the grandparent class. Multilevel inheritance allows you to create a hierarchy of classes, where each class builds upon the functionality of its parent class.
class Grandparent:
    def __init__(self, name):
        self.name = name

    def wisdom(self):
        print(f"{self.name} shares wisdom.")


class Parent(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)  # Call the constructor of the Grandparent class
        self.age = age

    def advice(self):
        print(f"{self.name} gives advice.")


class Child(Parent):
    def __init__(self, name, age, hobby):
        super().__init__(name, age)  # Call the constructor of the Parent class
        self.hobby = hobby

    def play(self):
        print(f"{self.name} is playing {self.hobby}.")


# Usage
grandparent = Grandparent("Grandpa")
parent = Parent("Dad", 40)
child = Child("Son", 10, "soccer")



grandparent.wisdom()  # Output: Grandpa shares wisdom.
parent.advice()  # Output: Dad gives advice.
child.play()   # Output: Son is playing soccer.
child.wisdom()  # Output: Son shares wisdom.
child.advice()  # Output: Son gives advice.



# 4. Hierarchical Inheritance
# Hierarchical inheritance is a type of inheritance in which multiple child classes inherit from a single parent class. This means that each child class can access the attributes and methods of the parent class, but they do not inherit from each other. Hierarchical inheritance allows you to create a common base class for multiple subclasses, which can share functionality while still having their own unique features.

class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print(f"{self.name} makes a sound.")



class Dog(Animal):
    def sound(self):
        print(f"{self.name} barks.")


class Cat(Animal):
    def sound(self):
        print(f"{self.name} meows.")


class Cow(Animal):
    def sound(self):
        print(f"{self.name} moos.")


# Usage
dog = Dog("Buddy")
cat = Cat("Whiskers")
cow = Cow("Bessie")


dog.sound()  # Output: Buddy barks.
cat.sound()  # Output: Whiskers meows.
cow.sound()  # Output: Bessie moos.



