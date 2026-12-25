# 10. What are default arguments?
# A default argument has a value in the function definition. Python uses it when the caller leaves that argument out.
def greet(name, message="Welcome"):
    print(message, name)

greet("Aman")
greet("Aman", "Hello")
