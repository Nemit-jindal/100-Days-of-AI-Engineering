# 15. What is **kwargs?
# **kwargs accepts any number of extra keyword arguments. Inside the function, they are collected into a dictionary. The name kwargs is a convention; ** is what matters.
def show_profile(**kwargs):
    print(kwargs)

show_profile(name="Aman", age=22)
# prints a dictionary with name and age
