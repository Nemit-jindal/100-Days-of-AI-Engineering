# 23. What is method overriding?
# Method overriding happens when a child class defines a method with the same name as a method in its parent class.

# The child provides its own implementation.

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


dog1 = Dog()
dog1.sound()