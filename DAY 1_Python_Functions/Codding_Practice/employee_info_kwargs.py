#Create a function that accepts employee information using **kwargs and prints all details.


def employee_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

employee_info(
    name="John Doe",
    age=30,
    department="HR",
    salary=50000
)
