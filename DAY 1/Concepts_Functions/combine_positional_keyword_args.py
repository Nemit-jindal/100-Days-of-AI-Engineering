# 12. Can we combine positional and keyword arguments?
# Yes. Put positional arguments first, followed by keyword arguments. A positional argument cannot follow a keyword argument in a normal call.
def employee(name, department, city):
    print(name, department, city)

employee("Aman", department="IT", city="Delhi")
