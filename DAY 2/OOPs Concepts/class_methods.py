# 18. What are class methods?
# Class methods operate on the class rather than an individual object.

# They use the @classmethod decorator and take cls as their first parameter.


class Student:
    college = "Punjabi University"  # Class attribute

    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college  # Modifying the class attribute


Student.change_college("IIT Delhi")  # Changing the college for all instances
print(Student.college)  # IIT Delhi