# 2. Multiple Inheritance

# One child inherits from multiple parents.

class Father:
    def father_method(self):
        print("Father")

class Mother:
    def mother_method(self):
        print("Mother")

class Child(Father, Mother):
    pass

obj = Child()
obj.father_method()
obj.mother_method()