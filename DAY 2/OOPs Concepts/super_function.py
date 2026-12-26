# 24. What is the super() function?
# super() allows a child class to access methods from the next class in the inheritance order.

# It is commonly used to call the parent's __init__() method.

class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name)  # Call the parent class's __init__ method
        self.age = age

student1 = Student("Nemit", 23)
print(student1.name)  # Nemit
print(student1.age)   # 23