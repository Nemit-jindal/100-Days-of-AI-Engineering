# 9. What are keyword arguments?
# You pass a value by naming its parameter, using parameter=value. Since names are specified, the order can be changed.

def introduce(name, city):
    print(name, "is from", city)

introduce(city="New York", name="Alice")  # Alice is from New York