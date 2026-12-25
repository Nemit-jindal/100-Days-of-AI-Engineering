#Write a function that accepts a list of dictionaries containing employee names and salaries and returns the employee with the highest salary.

def highest_salary(employees):
    if not employees:
        return None
    highest_paid_employee = max(employees, key=lambda x: x['salary'])
    return highest_paid_employee

# Example usage:
employees = [
    {"name": "Alice", "salary": 50000},
    {"name": "Bob", "salary": 60000},
    {"name": "Charlie", "salary": 70000}
]
print(highest_salary(employees))  # {'name': 'Charlie', 'salary': 70000}