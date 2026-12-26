# 14. What is the difference between instance attributes and class attributes?
# Instance attributes: Belong to individual objects.

# Class attributes: Are defined inside the class but outside its methods and are shared through the class.

class Student:

    college = "Punjabi University"  # Class attribute

    def __init__(self, name):
        self.name = name            # Instance attribute


student1 = Student("Nemit")
student2 = Student("Aman")

print(student1.name)
print(student2.name)

print(student1.college)
print(student2.college)

# Instance Attribute	            Class Attribute
# Belongs to an individual object	Belongs to the  class
# Usually defined using self	    Defined directly inside class
# Can differ between objects	    Shared unless overridden
# Example: name, age	            Example: college