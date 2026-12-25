#Write a function to find the second-largest number in a list without using sort().
def second_largest(numbers):
    if len(numbers) < 2:
        return None
    largest = second_largest = float('-inf')
    for n in numbers:
        if n > largest:
            second_largest = largest
            largest = n
        elif n > second_largest and n != largest:
            second_largest = n
    return second_largest

print(second_largest([1, 2, 3, 4, 5,5]))  # 4