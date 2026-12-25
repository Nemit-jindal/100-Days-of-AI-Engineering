#Write a function that accepts a list of numbers and returns two lists: even numbers and odd numbers.

def even_odd(numbers):
    even_numbers = [num for num in numbers if num % 2 == 0]
    odd_numbers = [num for num in numbers if num % 2 != 0]
    return even_numbers, odd_numbers

print(even_odd([1, 2, 3, 4, 5, 6]))  # ([2, 4, 6], [1, 3, 5])