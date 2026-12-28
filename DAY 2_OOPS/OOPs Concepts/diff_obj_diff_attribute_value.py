# 13. Can different objects have different attribute values?
# Yes. Each object can have its own instance attributes.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Nemit", 23)
student2 = Student("Aman", 22)

print(student1.name, student1.age)
print(student2.name, student2.age)

#Even though both objects belong to the same class, their values are different.