# 1. What is Object-Oriented Programming (OOP)?
# Object-Oriented Programming is a programming paradigm in which we organise code using classes and objects.

# An object combines:
# - Data (attributes): Information about something.
# - Behaviour (methods): Actions that something can perform.
# Example: A car has:
# - Attributes: brand, colour, speed.
# - Methods: start(), stop(), accelerate().
#OOP helps us organise large programs into reusable and manageable components.

class Car:
    def start(self):
        print("Car started")
    def stop(self):
        print("Car stopped")

car = Car()
car.start()  # Car started
car.stop()   # Car stopped
