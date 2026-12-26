# Q9.

# Create a Product class with:
# - Product name
# - Price
# - Quantity
# Create a method that calculates the total inventory value.

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_inventory_value(self):
        return self.price * self.quantity

# Create three product objects
product1 = Product("Laptop", 1000, 5)
product2 = Product("Smartphone", 500, 10)
product3 = Product("Tablet", 300, 7)

# Calculate and display the total inventory value for each product
print(f"{product1.name}: ${product1.total_inventory_value()}")
print(f"{product2.name}: ${product2.total_inventory_value()}")
print(f"{product3.name}: ${product3.total_inventory_value()}")