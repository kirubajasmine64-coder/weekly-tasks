def input_employee_details():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    basic_salary = float(input("Enter Basic Salary: "))
    
    return emp_id, name, basic_salary


#  gross salary
def calculate_gross_salary(basic_salary):
    hra = 0.20 * basic_salary      # 20% HRA
    da = 0.10 * basic_salary       # 10% DA
    gross_salary = basic_salary + hra + da
    
    return gross_salary, hra, da


#  deductions
def calculate_deductions(gross_salary):
    pf = 0.12 * gross_salary       # 12% PF
    tax = 0.05 * gross_salary      # 5% Tax
    total_deductions = pf + tax
    
    return total_deductions, pf, tax


#  final salary
def display_salary(emp_id, name, basic_salary, gross_salary, deductions, net_salary):
    print("\n--- Employee Salary Details ---")
    print("Employee ID      :", emp_id)
    print("Employee Name    :", name)
    print("Basic Salary     :", basic_salary)
    print("Gross Salary     :", gross_salary)
    print("Total Deductions :", deductions)
    print("Net Salary       :", net_salary)


# Main function
def main():
    emp_id, name, basic_salary = input_employee_details()
    
    gross_salary, hra, da = calculate_gross_salary(basic_salary)
    deductions, pf, tax = calculate_deductions(gross_salary)
    
    net_salary = gross_salary - deductions
    
    display_salary(emp_id, name, basic_salary, gross_salary, deductions, net_salary)

main()