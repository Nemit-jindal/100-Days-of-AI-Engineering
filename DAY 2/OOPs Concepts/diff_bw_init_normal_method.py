# __init__()	                                Normal Method
# Automatically called during initialisation	Called explicitly
# Initialises object attributes	                Performs specific operations
# Special method	                            User-defined method
# Commonly runs once per initialisation	        Can be called multiple times

class Student:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute

    def display(self):  # Normal Method
        print(f"Name: {self.name}, Age: {self.age}")

student1 = Student("Nemit", 23)
student1.display()  # Name: Nemit, Age: 23