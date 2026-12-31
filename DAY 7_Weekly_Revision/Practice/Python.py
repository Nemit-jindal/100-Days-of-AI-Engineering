def marks(*args):
    print("Average_MARKS:", sum(args)/len(args))
    print("Highesht MArks", max(args))

print(marks(32,32,12,35,21,64,75))

square=lambda x:x**2

print(square(2))


def student_details(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)

print(student_details(Name="Nemit",Result="Pass"))