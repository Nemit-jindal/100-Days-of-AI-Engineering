#Create a function that accepts two numbers and an operation (+, -, *, /) and returns the result.

def result(a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b != 0:
            return a / b
        else:
            return "Division by zero is not allowed."
    else:
        return "Invalid operation."

print(result(10, 5, '+'))  # 15
print(result(10, 5, '-'))  # 5
print(result(10, 5, '*'))  # 50
print(result(10, 5, '/'))  # 2.0