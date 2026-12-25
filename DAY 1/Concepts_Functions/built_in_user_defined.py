# 6. What is the difference between built-in and user-defined functions?
# Built-in functions come with Python, for example print(), len(), sum(), max() and type(). User-defined functions are written by you with def or lambda.

numbers=[1, 2, 3, 4, 5]
print(len(numbers))  # Built-in function to get the length of the list

def double(x):
    return x * 2

print(double(5))  # User-defined function to double a number