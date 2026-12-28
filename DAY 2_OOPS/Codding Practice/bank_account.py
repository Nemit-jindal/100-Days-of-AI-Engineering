# Q4. Bank account

# Create a BankAccount class with:
# - Account holder
# - Balance
# Implement:
# - deposit()
# - withdraw()
# - check_balance()
# Ensure a withdrawal cannot make the balance negative.

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if self.balance - amount >= 0:
                self.balance -= amount
                print(f"Withdrew: {amount}. New balance: {self.balance}")
            else:
                print("Insufficient funds for this withdrawal.")
        else:
            print("Withdrawal amount must be positive.")

    def check_balance(self):
        return self.balance

account1 = BankAccount("Alice", 1000)
account1.deposit(500)
account1.withdraw(200)
print("Current balance:", account1.check_balance())