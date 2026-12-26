# Polymorphism means different objects can respond to the same method call in different ways.

class Dog:

    def sound(self):
        print("Bark")


class Cat:

    def sound(self):
        print("Meow")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

# Both objects use the same method name, sound(), but behave differently.

# Real-world example: Different payment methods can implement a common pay() operation.