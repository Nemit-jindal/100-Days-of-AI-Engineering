
def calculate_avg(a,b,c):
    return (a+b+c)/3

print(calculate_avg(25.3,34,0.56))


square=lambda x:x**2
print(square(2))


def total(*args):
    return sum(args)

print(total(1,2,3,4,23,23.01,32.98))


def student_details(**kwargs):
    for key, value in kwargs.items():
        print(key,value)

student_details(Name="Nemit",Gender="Male",College="Punjabi University")