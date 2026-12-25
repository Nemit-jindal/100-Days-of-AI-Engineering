#Create a function that accepts any number of keyword arguments and displays student information.
# student_info(
#     name="Rahul",
#     age=22,
#     branch="ECE",
#     university="Punjabi University"
# )

def student_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

student_info(
    name="Rahul",
    age=22,
    branch="ECE",
    university="Punjabi University"
)
