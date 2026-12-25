# 22. Can lambda functions accept multiple arguments?
# Yes. A lambda can accept multiple parameters separated by commas, but its body must still be one expression.
add = lambda a, b: a + b
print(add(10, 20))  # 30
