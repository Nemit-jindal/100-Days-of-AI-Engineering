# Explain and implement encapsulation using a bank account.

# Use a private-style attribute for balance and provide methods to deposit and withdraw money. Validate the operations.

class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.__balance = initial_balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount}. New balance: ${self.__balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdrew: ${amount}. New balance: ${self.__balance}.")
            else:
                print("Insufficient funds for withdrawal.")
        else:
            print("Withdrawal amount must be positive.")

    def get_balance(self):
        return self.__balance  # Method to access the private balance attribute

# Example usage:
account = BankAccount("123456789", 1000)
account.deposit(500)  # Deposited: $500. New balance: $1500.
account.withdraw(200)  # Withdrew: $200. New balance: $1300.
print(f"Current balance: ${account.get_balance()}.")  # Current balance: $
