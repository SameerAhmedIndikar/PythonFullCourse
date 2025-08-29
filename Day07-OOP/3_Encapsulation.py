# 3_Encapsulation.py
"""
This file explains the OOP concept of Encapsulation in Python.

Description:
- Encapsulation is the concept of wrapping data (attributes) and methods that operate on the data into a single unit or class.
- It restricts direct access to some of an object's components, which is a means of preventing accidental interference and misuse.
- In Python, encapsulation is implemented using private and protected attributes by prefixing attribute names with underscores.
- Private attributes are prefixed with double underscores (__), which triggers name mangling to make it harder to access from outside the class.

This example demonstrates encapsulation by using private attributes and getter/setter methods.
"""
# Example 1
class Student:
    def __init__(self, name, marks):
        self.name = name           # Public
        self.__marks = marks       # Private (with __)

    def show(self):
        print(f"Name: {self.name}, Marks: {self.__marks}")

    def update_marks(self, new_marks):
        if new_marks >= 0:
            self.__marks = new_marks
        else:
            print("Invalid marks!")

s = Student("Sameer", 90)
s.show()               # ✅ Allowed

print(s.name)          # ✅ Allowed

print(s.__marks)       # ❌ Error: private variable

# Example 2

class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Invalid withdrawal amount or insufficient funds.")

    def get_balance(self):
        return self.__balance

# Usage
acc = Account("Alice", 1000)
acc.deposit(500)          # Deposited 500. New balance: 1500
acc.withdraw(200)         # Withdrew 200. New balance: 1300
print(acc.get_balance())  # Output: 1300

# Trying to access private attribute directly will raise an error or is discouraged
# print(acc.__balance)    # AttributeError
