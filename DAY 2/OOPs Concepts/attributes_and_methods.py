# 6. What are attributes and methods?
# Attributes: Variables that store information about an object or class.

# Methods: Functions defined inside a class that perform operations.

# Here:
# - name and age are attributes.
# - display() is a method.

class Student:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute

    def display(self):  # Method
        print(f"Name: {self.name}, Age: {self.age}")

student1 = Student("Nemit", 23)
student1.display()  # Name: Nemit, Age: 23