# 4. What happens if a function doesn't have a return statement?
# Python returns None automatically when a function finishes without a return statement. None represents the absence of a returned value.

def greet():
    print("Hello, welcome to the program!")

result = greet()  # This function doesn't return anything
print("The result of greet() is:", result)  # This will print None