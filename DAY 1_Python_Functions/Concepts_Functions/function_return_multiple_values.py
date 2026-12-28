# 5. Can a function return multiple values?
# Yes. Separate returned values with commas. Python packages them into a tuple, which can be unpacked into separate variables.

def get_user():
    return "Alice", 30

name, age = get_user()
print("Name:", name)
print("Age:", age)

