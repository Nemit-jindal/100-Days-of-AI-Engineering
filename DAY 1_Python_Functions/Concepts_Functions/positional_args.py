# 8. What are positional arguments?
# Values are matched to parameters by their order. The first value goes to the first parameter, the second to the second, and so on.

def introduce(name,city):
    print(name, "is from", city)
introduce("Alice", "New York")  # Alice is from New York
