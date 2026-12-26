# 4. Hierarchical Inheritance

# Multiple child classes inherit from one parent.

class Animal:
    def eat(self):
        print("Eating...")

class Dog(Animal):
    def bark(self):
        print("Barking...")

class Cat(Animal):
    def meow(self):
        print("Meowing...")

dog = Dog()
dog.eat()  # Eating...
dog.bark()  # Barking...

cat = Cat()
cat.eat()  # Eating...
cat.meow()  # Meowing...