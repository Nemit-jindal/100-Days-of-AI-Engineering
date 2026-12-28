# Abstraction means exposing essential functionality while hiding internal implementation details.

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(Payment):

    def pay(self, amount):
        print("Paid", amount, "using credit card")


payment = CreditCardPayment()
payment.pay(1000)

# Here, the Payment class defines what a payment method must provide, while the child class implements how it works.

# Real-world example: When you use an ATM, you select withdrawal and enter an amount. You don't need to understand the internal banking system.