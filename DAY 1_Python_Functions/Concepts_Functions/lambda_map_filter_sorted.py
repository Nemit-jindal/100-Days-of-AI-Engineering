# 24. What is the use of lambda with map(), filter() and sorted()?
# map() applies a function to each item and produces an iterator of transformed values. filter() keeps items for which the function returns True. sorted() returns a new sorted list; its key argument can use lambda to choose the sort value.


numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x*x, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
students = [("Aman", 85), ("Riya", 92), ("Neha", 78)]
by_marks = sorted(students, key=lambda student: student[1])

print(squares)   # [1, 4, 9, 16, 25]
print(evens)     # [2, 4]
print(by_marks)  # sorted by marks, low to high
