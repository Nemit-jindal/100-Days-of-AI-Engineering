# 7. What is variable scope? Explain local and global variables.
# Scope is where a variable can be accessed. A local variable is created inside a function and is normally available only there. A global variable is defined outside functions and can be read throughout the module. Use global to reassign a global name inside a function, but avoid doing so unless needed.

company="Infosys"  # Global variable

def show_details():
    employee_name="Aman"  # Local variable
    print("Employee Name:", employee_name)
    print("Company:", company)  # Accessing global variable

show_details()