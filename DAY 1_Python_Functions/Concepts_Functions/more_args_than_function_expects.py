# 13. What happens if we pass more arguments than a function expects?
# If a function has a fixed number of parameters, extra positional arguments or unexpected keyword arguments cause a TypeError. Use *args or **kwargs when you intentionally want to accept extra arguments.

def example_function(a, b):
    print(a, b) 

example_function(1, 2)  # Works fine
example_function(1, 2, 3)  # TypeError: example_function() takes 2 positional arguments but 3 were given