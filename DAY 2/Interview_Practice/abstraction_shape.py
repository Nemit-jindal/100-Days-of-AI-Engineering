# Create an abstract class called Shape with an abstract method area().

# Implement two child classes:
# - Circle
# - Rectangle
# Calculate their areas.

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Create objects of Circle and Rectangle and calculate their areas
circle = Circle(5)  
rectangle = Rectangle(4, 6)
print(f"Area of Circle: {circle.area()}")
print(f"Area of Rectangle: {rectangle.area()}")