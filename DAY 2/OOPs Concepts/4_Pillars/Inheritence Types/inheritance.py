# 21. What is inheritance in Python?
# Inheritance allows one class to acquire the attributes and methods of another class.

# The existing class is called the parent class or base class.

# The new class is called the child class or derived class.

class Animal:
    def eat(self):
        print("Eating...")

class Dog(Animal):  # Dog inherits from Animal
    def bark(self):
        print("Barking...")

dog = Dog()
dog.eat()  # Eating...
dog.bark()  # Barking...