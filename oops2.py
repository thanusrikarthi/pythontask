class Employee:
    def __init__ (self,name,basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

class Developer(Employee):
    def calculate_salary(self):
        return self.basic_salary + (self.basic_salary * 0.20)

class Manager(Employee):
    def calculate_salary(self):    
        return self.basic_salary + (self.basic_salary * 0.30)

class intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000

e1 =  Developer("Arun",30000)
e2 = Manager("Priya",40000)
e3 = intern("Kumar",10000)

employees = [e1,e2,e3]

for emp in employees:
    print("Employee:",emp.name)
    print("Salary: ",emp.calculate_salary())
    print()
            