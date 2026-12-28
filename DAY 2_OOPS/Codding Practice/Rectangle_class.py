# Q3. Rectangle class

# Create a class that accepts length and breadth.

# Implement methods to calculate:
# - Area
# - Perimeter

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth) 

area = Rectangle(5, 3)
print("Area:", area.area())
perimeter = Rectangle(5, 3)
print("Perimeter:", perimeter.perimeter())