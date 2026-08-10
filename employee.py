class Employee:
    def __init__(self, eid, ename, sal):
        self.eid = eid
        self.ename = ename
        self.sal = sal

    def calc_sal(self):
        return self.sal

    def show_sal(self):
        print(f"ID: {self.eid}")
        print(f"Name: {self.ename}")
        print(f"Salary: {self.sal}")


class AcademicEmployee(Employee):
    def __init__(self, employee_id, employee_name, basic_salary,
                 academic_allowance, research_allowance):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.basic_salary = basic_salary
        self.academic_allowance = academic_allowance
        self.research_allowance = research_allowance

    def calculate_salary(self):
        return self.basic_salary + self.academic_allowance + self.research_allowance

    def display_salary(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Employee Name: {self.employee_name}")
        print(f"Basic Salary: {self.basic_salary}")
        print(f"Academic Allowance: {self.academic_allowance}")
        print(f"Research Allowance: {self.research_allowance}")
        print(f"Total Monthly Salary: {self.calculate_salary()}")


class NonAcademicEmployee(Employee):
    def __init__(self, employee_id, employee_name, basic_salary,
                 overtime_hours, overtime_rate, service_allowance):
        
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.basic_salary = basic_salary
        self.overtime_hours = overtime_hours
        self.overtime_rate = overtime_rate
        self.service_allowance = service_allowance

    def calculate_salary(self):
        return self.basic_salary + (self.overtime_hours * self.overtime_rate) + self.service_allowance

    def display_salary(self):
        
        print(f"Employee ID: {self.employee_id}")
        print(f"Employee Name: {self.employee_name}")
        print(f"Basic Salary: {self.basic_salary}")
        print(f"Overtime Hours: {self.overtime_hours}")
        print(f"Overtime Rate: {self.overtime_rate}")
        print(f"Service Allowance: {self.service_allowance}")
        print(f"Total Monthly Salary: {self.calculate_salary()}")


def display_salary_details(employees):
    for employee in employees:
        print("=" * 30)
        employee.display_salary()
        print()


academic_employee = AcademicEmployee("A001", "Sarath", 50000, 7000, 3000)
non_academic_employee = NonAcademicEmployee("N001", "Jagath", 40000, 8, 1500, 2000)
display_salary_details([academic_employee, non_academic_employee])
