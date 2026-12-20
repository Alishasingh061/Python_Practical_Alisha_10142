# Name: Alisha
# Roll Number: 10142
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
                f"{type(self).__name__:<20}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=0.20, da_pct=0.10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + self.hra_pct + self.da_pct) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"({self.hours_worked}h @ {self.hourly_rate})"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def display_info(self):
        return super().display_info() + f"(attendance {self.attendance_pct}%)"


staff = [
    FullTimeEmployee(1, "Dr. Sharma", "CS", 60000, bonus=5000),
    FullTimeEmployee(2, "Prof. Mehta", "Maths", 55000, bonus=3000),
    PartTimeEmployee(3, "Rahul Verma", "Physics", 600, 80),
    PartTimeEmployee(4, "Neha Joshi", "English", 500, 64),
    Intern(5, "Priya Singh", "CS", 10000, 90),
    Intern(6, "Aman Gupta", "Admin", 8000, 75),
]

print("=" * 78)
print("                UNIVERSITY MONTHLY PAYROLL REPORT")
print("=" * 78)
print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<20}{'Details':<24}{'Salary':>10}")
print("-" * 78)
total = 0
for emp in staff:  # polymorphism: same call, different behaviour
    salary = emp.calculate_salary()
    total += salary
    info = emp.display_info()
    print(f"{info:<62}{salary:>16,.2f}")
print("-" * 78)
print(f"{'TOTAL MONTHLY EXPENDITURE':<62}{total:>16,.2f}")
