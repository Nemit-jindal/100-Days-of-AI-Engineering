#Create a function that accepts a person's name, age and city using keyword arguments.

def person(name,age,city):
    return f"{name} is {age} years old and lives in {city}."

print(person(name="Aman", age=22, city="Delhi"))