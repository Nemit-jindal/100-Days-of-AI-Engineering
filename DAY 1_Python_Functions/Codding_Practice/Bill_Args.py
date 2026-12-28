#Create a function that accepts multiple product prices using *args and calculates the total bill.

def total_bill(*args):
    return sum(args)

print(total_bill(100, 200, 300))  # 600