# self refers to the current object.

# It allows us to access and modify the attributes and methods belonging to that particular object.

# Notice that self.name accesses the name of the object calling the method.

# Important: self is a Python convention, not a reserved keyword. However, you should always use self for instance methods.

class Student:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute

    def display(self):  # Method
        print(f"Name: {self.name}, Age: {self.age}")

student1 = Student("Nemit", 23)
student1.display()  # Name: Nemit, Age: 23