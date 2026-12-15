class Employee:
    EmployeeName = "Manikandan"
    BasicSalary = 15000
    def calculate_salary(self):
        pass
class Developer(Employee):
    def calculate_salary(self):
        return self.BasicSalary + (self.BasicSalary * 20 / 100)
class Manager(Employee):
    def calculate_salary(self):
        return self.BasicSalary + (self.BasicSalary * 30 / 100)
class Intern(Employee):
    def calculate_salary(self):
        return self.BasicSalary + 2000
d1 = Developer()
m1 = Manager()
i1 = Intern()
employees = [d1, m1, i1]
for emp in employees:
    print("Employee Name:", emp.EmployeeName)
    print("Total Salary:", emp.calculate_salary())

