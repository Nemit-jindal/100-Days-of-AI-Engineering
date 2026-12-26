# Create an Employee class with a class attribute:
class Employee:
    company = "ABC Corp"  # Class attribute

    def __init__(self, name, salary):
        self.name = name      # Instance attribute
        self.salary = salary  # Instance attribute

# Create two employees
emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

# Demonstrate the difference
print(f"{emp1.name} works at {emp1.company}")
print(f"{emp2.name} works at {emp2.company}")
print(f"{emp1.name}'s salary: ${emp1.salary}")
print(f"{emp2.name}'s salary: ${emp2.salary}")