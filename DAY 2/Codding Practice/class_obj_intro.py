# Q1. Student class

# Create a Student class with:
# - Name
# - Age
# - Marks
# Create three student objects and display their details.

class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}")

student1 = Student("Nemit", 23, 85)
student2 = Student("Aman", 22, 90)