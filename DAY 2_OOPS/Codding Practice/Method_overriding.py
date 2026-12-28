# Q12. Method overriding

# Create a parent class Animal with a method sound().

# Create child classes:
# - Dog
# - Cat
# - Cow
# Override the sound() method in each class.

class Animal:
    def sound(self):
        return "Some generic animal sound"

class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

class Cow(Animal):
    def sound(self):
        return "Moo!"

# Create objects of each class and call the sound() method
dog = Dog()
cat = Cat()
cow = Cow()
print(f"Dog sound: {dog.sound()}")
print(f"Cat sound: {cat.sound()}")
print(f"Cow sound: {cow.sound()}")