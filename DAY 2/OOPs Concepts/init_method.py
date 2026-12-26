# 10. What is the __init__() method?
# __init__() is a special Python method that automatically runs when an object is initialised.

# Its main purpose is to initialise an object's attributes.

class Student:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute

student1 = Student("Nemit", 23)  # Creating an object of the Student class
print(student1.name)  # Nemit
print(student1.age)   # 23