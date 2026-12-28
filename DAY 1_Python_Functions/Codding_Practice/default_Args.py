#Create a function calculate_salary() that accepts basic salary and bonus. Set the default bonus to ₹5,000.

def salaryy(base,bonus=5000):
    return base + bonus

print(salaryy(10000))  # 15000