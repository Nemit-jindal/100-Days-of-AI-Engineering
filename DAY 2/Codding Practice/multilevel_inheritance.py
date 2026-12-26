# Q11. Multilevel inheritance

# Create the following inheritance structure:

# Person
#   |
# Employee
#   |
# Manager

# Each class should have its own attributes and methods.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")
class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)  # Call the parent class constructor
        self.salary = salary

    def display_info(self):
        super().display_info()  # Call the parent class method
        print(f"Salary: {self.salary}")
class Manager(Employee):
    def __init__(self, name, age, salary, department):
        super().__init__(name, age, salary)  # Call the parent class constructor
        self.department = department

    def display_info(self):
        super().display_info()  # Call the parent class method
        print(f"Department: {self.department}")

object1=Manager('Nemit',34,12443, 'IT')

object1.display_info()