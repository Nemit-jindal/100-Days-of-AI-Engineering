# 21. How is lambda different from a normal function?
# A normal function is usually defined with def, can have a name and can contain multiple statements. A lambda is a compact function expression with one expression in its body. Use def for complex logic and lambda for short operations.
def square(number):
    return number * number

square_lambda = lambda number: number * number
print(square(4), square_lambda(4))
