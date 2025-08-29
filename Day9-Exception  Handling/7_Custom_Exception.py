"""
7_Custom_Exception.py

Creating and using custom exception classes.
"""
class BankBalanceError(Exception):
    def __init__(self, balance, message="Insufficient balance!"):
        self.balance = balance
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message} Your balance: ₹{self.balance}"

def withdraw(amount, balance):
    if amount > balance:
        raise BankBalanceError(balance)
    print("Withdrawal successful.")

try:
    withdraw(100, 200)
except BankBalanceError as e:
    print(e)
