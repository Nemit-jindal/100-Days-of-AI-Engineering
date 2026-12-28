# Create a parent class Vehicle and child class Bike.

# Use super() to initialise parent attributes.

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")
class Bike(Vehicle):
    def __init__(self, brand, model, engine_capacity):
        super().__init__(brand, model)  # Call the parent class constructor
        self.engine_capacity = engine_capacity

    def display_info(self):
        super().display_info()  # Call the parent class method
        print(f"Engine Capacity: {self.engine_capacity}cc")

bike1 = Bike("Yamaha", "R15", 155)
bike1.display_info()