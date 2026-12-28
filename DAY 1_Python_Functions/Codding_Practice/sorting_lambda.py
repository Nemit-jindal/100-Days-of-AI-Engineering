#Sort the following list of tuples by the second element using lambda.

students = [
    ("Aman", 85),
    ("Rahul", 92),
    ("Priya", 78),
    ("Simran", 95)
]

result=sorted(students, key=lambda x: x[1])
print(result)  # [('Priya', 78), ('Aman', 85), ('Rahul', 92), ('Simran', 95)]