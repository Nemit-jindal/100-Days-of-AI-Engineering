# 12. Can a class have multiple objects?
# Yes! A single class can create multiple objects.

class Student:

    def __init__(self, name):
        self.name = name

student1 = Student("Nemit")
student2 = Student("Aman")
student3 = Student("Rahul")