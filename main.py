from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    department: str
    salary: float

def report_employees(lines):
    employees = []
    for line in lines:
        employee = Employee(line.split(",")[0], line.split(",")[1], float(line.split(",")[2]))
        employees.append(employee)
    highest_salary_emp = max(employees, key=lambda x: x.salary)
    lowest_salary_emp = min(employees, key=lambda x: x.salary)
    avg_salary_emp = sum(emp.salary for emp in employees) / len(employees)
    string_report =f"== SALARY REPORT ==\n Avarage Salary: {avg_salary_emp:.2f}\n\n Highest Salary:\n {highest_salary_emp.name} - {highest_salary_emp.department} - {highest_salary_emp.salary:.2f}\n\n Lowest Salary:\n {lowest_salary_emp.name} - {lowest_salary_emp.department} - {lowest_salary_emp.salary:.2f}\n\n Employees with higher than average salary:\n"
    for emp in employees:
        if (emp.salary > avg_salary_emp):
            string_report += f" {emp.name} - {emp.department} - {emp.salary:.2f}\n"
    return string_report

with open("employees.csv", "r") as file:
    next(file) # skip header
    lines = file.read().splitlines()
    report = report_employees(lines)
    print(report)
    with open("salary_report.txt", "w") as file:
        file.write(report)