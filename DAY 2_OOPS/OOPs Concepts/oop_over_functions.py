# Why do we use OOP instead of writing everything using functions?
# Functions are useful for small programs, but larger applications can become difficult to manage when data and functions are scattered separately.

# OOP helps us:
# 1. Organise related data and functions together.
# 2. Reuse code through inheritance and composition.
# 3. Maintain large applications.
# 4. Represent real-world entities.
# 5. Make code easier to extend and test.

# Both approaches work. OOP becomes particularly useful when applications grow.

#Example without OOP:

student_name="Nemit"
student_age=23

def display_student_info(name, age):
    print(f"Name: {name}, Age: {age}")

display_student_info(student_name, student_age)  # Name: Nemit, Age: 23

#Example with OOP:

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

student = Student("Nemit", 23)
student.display_info()  # Name: Nemit, Age: 23