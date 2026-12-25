# 14. What is *args?
# *args accepts any number of extra positional arguments. Inside the function, those values are collected into a tuple. The name args is a convention; the * is what matters.
def add_all(*args):
    print(args)       # (10, 20, 30)
    return sum(args)

print(add_all(10, 20, 30))  # 60
