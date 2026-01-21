class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def calculate_pay(self):
        return self.salary

class manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def calculate_pay(self):
        return self.salary + self.bonus
    
EM1 = Employee("John", 50000)
EM2 = manager("Jane", 60000, 10000)
print("Employee Pay:", EM1.calculate_pay())
print("Manager Pay:", EM2.calculate_pay())



