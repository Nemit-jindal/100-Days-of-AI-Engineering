#Create a function that accepts a number and returns whether it is even or odd.

def even_or_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(even_or_odd(5))  # Odd
print(even_or_odd(4))  # Even