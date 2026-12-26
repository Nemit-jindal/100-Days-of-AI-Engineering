# Q2. Employee class

# Create an Employee class with:
# - Employee ID
# - Name
# - Salary
# - Department
# Create two employees and display their information.

class Employee:
    def __init__(self, emp_id, name, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.department = department

    def display_info(self):
        print(f"Employee ID: {self.emp_id}, Name: {self.name}, Salary: {self.salary}, Department: {self.department}")   


employee1 = Employee(1, "John Doe", 50000, "IT")
employee2 = Employee(2, "Jane Smith", 60000, "HR")

employee1.display_info()
employee2.display_info()
