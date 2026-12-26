# 15. What is a constructor?
# A constructor is the mechanism involved in creating and initialising an object.

# In beginner-level Python, __init__() is commonly called the constructor.

# Technically:
# - __new__() creates the object.
# - __init__() initialises the object.

class Student:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute

student1 = Student("Nemit", 23)  # Creating an object of the Student class
print(student1.name)  # Nemit
print(student1.age)   # 23