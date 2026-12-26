# Q10. Single inheritance

# Create a parent class Person with name and age.

# Create a child class Employee that inherits from Person and adds salary.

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

employee1 = Employee("John Doe", 30, 50000)
employee1.display_info()
