class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def calculate_salary(self):
        return self.salary
class Developer(Employee):
    def calculate_salary(self):
        return self.salary + (self.salary * 20 / 100)
class Manager(Employee):
    def calculate_salary(self):
        return self.salary + (self.salary * 30 / 100)
class Intern(Employee):
    def calculate_salary(self):
        return self.salary + 2000
d1 = Developer("Manikandan", 15000)
m1 = Manager("Anu", 20000)
i1 = Intern("Ravi", 10000)
employees = [d1, m1, i1]
for emp in employees:
    print(emp.name, "Total Salary:", emp.calculate_salary())
