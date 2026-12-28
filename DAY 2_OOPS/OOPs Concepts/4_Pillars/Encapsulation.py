# Encapsulation means combining data and methods inside a class and controlling how internal data is accessed or modified.

class BankAccount:

    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())

# Here, _balance is conventionally treated as an internal attribute.

# Python doesn't enforce strict private access through a single underscore; it signals intended internal use.

# Real-world example: A banking application should provide controlled operations to deposit or withdraw money rather than letting every part of the application modify account data arbitrarily.