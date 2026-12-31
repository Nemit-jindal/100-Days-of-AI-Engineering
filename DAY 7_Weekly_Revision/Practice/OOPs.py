# Requirements:
# 1. Constructor with account holder and balance.
# 2. Method to deposit money.
# 3. Method to withdraw money.
# 4. Method to display balance.
# 5. Create a subclass SavingsAccount.
# 6. Use inheritance.
# 7. Override one method.
# 8. Use encapsulation for the balance.


class BankAccount:

    def __init__(self,holder,balance):
        self.holder=holder
        self.__balance=balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"Deposited:{amount}")
        else:
            print("Deposit amount must be positive")

    def withdraw(self,amount):
        if 0< amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdrawn:{amount}")
        else:
            print("Insufficient Balane")

    def display_balance(self):
        print(f"Account Holder:{self.holder} | Balance: {self.__balance}")

class SavingsAccount(BankAccount):
    def display_balance(self):
        print(f"[Saving Accounnt] Holder: {self.holder}")
        super().display_balance()


account=SavingsAccount("Aman",5000)
account.deposit(2000)
account.withdraw(1000)
account.display_balance()
