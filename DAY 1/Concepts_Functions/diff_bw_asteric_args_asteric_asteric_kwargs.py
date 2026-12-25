# 16. What is the difference between *args and **kwargs?
# *args collects extra positional values; **kwargs collects extra named values. *args is a tuple and **kwargs is a dictionary.

# 17. What data types do they collect?
# *args creates a tuple. **kwargs creates a dictionary. The values inside either collection can be of different Python types.

# 18. Can we use both in the same function?
# Yes. A common order is regular parameters, then *args, then any keyword-only parameters, and finally **kwargs.

# 19. Why are they useful when designing flexible functions?
# They help when the number of arguments is not known in advance. They are useful in reusable utilities, wrappers, decorators and forwarding arguments to another function. Use fixed parameters when they make the function clearer.


def example(*args, **kwargs):
    print("Positional:", args)
    print("Keyword:", kwargs)

example(10, 20, name="Aman", city="Delhi")
