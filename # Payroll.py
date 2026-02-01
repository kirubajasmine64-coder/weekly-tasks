employees = {}

def add_employee(emp_id, name, basic_salary):
    employees[emp_id] = {
        "name": name,
        "basic": basic_salary
    }

def calculate_salary(emp_id, bonus=0, deduction=0):
    basic = employees[emp_id]["basic"]
    total_salary = basic + bonus - deduction
    return total_salary

def generate_report():
    for emp_id, data in employees.items():
        salary = calculate_salary(emp_id)
        print("ID:", emp_id)
        print("Name:", data["name"])
        print("Salary:", salary)
        print("-----------")

# Example usage
add_employee(1, "Alice", 20000)
add_employee(2, "Bob", 25000)

print("Final Salary:", calculate_salary(1, bonus=2000, deduction=500))
generate_report()
