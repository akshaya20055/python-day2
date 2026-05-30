employee_name = input("Enter employee name: ")
basic_salary = float(input("Enter basic salary: "))

hra = basic_salary * 0.20
da = basic_salary * 0.10
total_salary = basic_salary + hra + da

print("\nEmployee Name:", employee_name)
print("Basic Salary:", basic_salary)
print("HRA:", hra)
print("DA:", da)
print("Total Salary:", total_salary)
