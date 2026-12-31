class Employee:
    company="Infosys"

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display(self):
        print(self.name,self.salary)

    @classmethod
    def company_name(cls):
        print(cls.company)

    @staticmethod
    def greet():
        print("Welcome")


class Developer(Employee):
    def __init__(self, name, salary,language):
        super().__init__(name, salary)
        self.language=language

    def display(self):
        print(self.name,self.salary,self.language)

emp= Developer("Aman",40000,"Python")

emp.display()
emp.company_name()
emp.greet()