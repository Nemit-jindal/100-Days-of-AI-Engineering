# 11. What is the difference between positional and keyword arguments?
# Positional arguments depend on order. Keyword arguments identify values by parameter name, so their order does not matter.
def book_ticket(name, destination):
    print(name, destination)

book_ticket("Riya", "Jaipur")
book_ticket(destination="Jaipur", name="Riya")
