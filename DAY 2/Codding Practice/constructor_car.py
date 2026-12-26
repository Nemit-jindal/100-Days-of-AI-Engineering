# Create a Car class with a constructor accepting brand, model and price.

# Create three different car objects.

class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Price: ${self.price}")

car1 = Car("Toyota", "Camry", 25000)
car2 = Car("Honda", "Civic", 22000)
car3 = Car("Ford", "Mustang", 35000)

car1.display_info()
car2.display_info()
car3.display_info()