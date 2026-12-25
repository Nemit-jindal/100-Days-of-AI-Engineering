#Create a function that finds the largest number from any number of arguments.

def max_args(*args):
    return max(args)

print(max_args(1, 5, 3, 9, 2))  # 9