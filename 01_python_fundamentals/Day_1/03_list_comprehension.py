# Problem 03 — Introduction to List Comprehension

employees = [
    {"name": "Aarav", "salary": 45000, "active": True},
    {"name": "Sita", "salary": 75000, "active": False},
    {"name": "Ram", "salary": 60000, "active": True},
    {"name": "Nisha", "salary": 85000, "active": True},
    {"name": "Bikash", "salary": 35000, "active": False},
    {"name": "Anita", "salary": 95000, "active": True}
]

# 1. Names of all employees.
employee_name = [
    employee["name"]
    for employee in employees
]

print("Names of all employees are:",employee_name)

# 2. Names of all active employees
active_employees = [
    employe["name"]
    for employe in employees
    if employe["active"]
]
print("Names of all active employees are:",active_employees)

# 3. Names of active employees earning more than 50,000.
conditional_active_employees = [
    employe["name"]
    for employe in employees
    if employe["salary"] > 50000 and employe["active"]
]
print("Names of active employees earning more than 50k are:", conditional_active_employees)

# 4. Salaries of all employees after a 10% increment, rounded to two decimal places.
increment_salaries_employees = [
    round(employe["salary"] * 1.1, 2)
    for employe in employees
]
print("Salaries of all employees after a 10% increment, rounded to two decimal places are:", increment_salaries_employees)