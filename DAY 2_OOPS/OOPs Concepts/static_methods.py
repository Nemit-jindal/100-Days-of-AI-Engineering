# 19. What are static methods?
# Static methods are methods that do not require access to instance attributes or class attributes.

# They use the @staticmethod decorator.

class Student:
    @staticmethod
    def is_adult(age):
        return age >= 18

print(Student.is_adult(20))  # True

#A static method is useful for utility operations logically related to the class.                                                            