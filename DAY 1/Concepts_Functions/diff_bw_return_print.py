# 3. What is the difference between return and print()?
# print() displays information on the screen. return sends a result back to the caller so it can be stored or used in another calculation.

def add_print(a, b):
    print("The sum is:", a + b)

def add_return(a, b):
    return a + b

result = add_return(5, 10)
add_print(5, 10)
print("The sum is:", result*2)  # Using the returned value in another calculation