# 3. Multilevel Inheritance

# A class inherits from another child class.


class Grandparent:
    def grandparent_method(self):
        print("Grandparent")

class Parent(Grandparent):
    def parent_method(self):
        print("Parent")

class Child(Parent):
    def child_method(self):
        print("Child")

obj = Child()
obj.grandparent_method()  # Grandparent
obj.parent_method()  # Parent
obj.child_method()  # Child