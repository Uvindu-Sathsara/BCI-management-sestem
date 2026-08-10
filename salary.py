class Employee:
    
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary
    
    def calculate_salary(self):
        return self.salary


class AcademicEmployee(Employee):
    
    def __init__(self, id, name, salary, academic_bonus, research_bonus):
        self.id = id
        self.name = name
        self.salary = salary
        self.academic_bonus = academic_bonus
        self.research_bonus = research_bonus
    
    def calculate_salary(self):
        return self.salary + self.academic_bonus + self.research_bonus


class NonAcademicEmployee(Employee):
    
    def __init__(self, id, name, salary, overtime_hours, overtime_rate, service_bonus):
        self.id = id
        self.name = name
        self.salary = salary
        self.overtime_hours = overtime_hours
        self.overtime_rate = overtime_rate
        self.service_bonus = service_bonus
    
    def calculate_salary(self):
        overtime_pay = self.overtime_hours * self.overtime_rate
        return self.salary + overtime_pay + self.service_bonus

teacher = AcademicEmployee(
    id="E001",
    name="Dr. John Smith",
    salary=50000,
    academic_bonus=5000,
    research_bonus=3000
)

assistant = NonAcademicEmployee(
    id="E002",
    name="Alice Johnson",
    salary=40000,
    overtime_hours=10,
    overtime_rate=500,
    service_bonus=2000
)

print("=" * 50)
print("ACADEMIC EMPLOYEE SALARY DETAILS")
print("=" * 50)
print(f"Employee ID: {teacher.id}")
print(f"Employee Name: {teacher.name}")
print(f"Basic Salary: Rs. {teacher.salary}")
print(f"Academic Allowance: Rs. {teacher.academic_bonus}")
print(f"Research Allowance: Rs. {teacher.research_bonus}")
print(f"Total Monthly Salary: Rs. {teacher.calculate_salary()}")

print("\n")

print("=" * 50)
print("NON-ACADEMIC EMPLOYEE SALARY DETAILS")
print("=" * 50)
print(f"Employee ID: {assistant.id}")
print(f"Employee Name: {assistant.name}")
print(f"Basic Salary: Rs. {assistant.salary}")
print(f"Overtime Hours: {assistant.overtime_hours}")
print(f"Overtime Rate: Rs. {assistant.overtime_rate}")
print(f"Overtime Allowance: Rs. {assistant.overtime_hours * assistant.overtime_rate}")
print(f"Service Allowance: Rs. {assistant.service_bonus}")
print(f"Total Monthly Salary: Rs. {assistant.calculate_salary()}")
print("=" * 50)
