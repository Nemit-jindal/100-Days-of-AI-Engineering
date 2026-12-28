# 17. What are instance methods?
# Instance methods are methods that operate on individual objects.

# They take self as their first parameter.

class Student:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

student1 = Student("Nemit", 23)
student1.display_info()  # Name: Nemit, Age: 23

#display() is an instance method.