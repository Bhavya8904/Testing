from demo2_package.employee_module import Employee

Employee.company_name="Deloitte"
print(Employee.company_name)

emp1=Employee()
emp2=Employee()

emp1.emp_id=101
emp1.emp_name="John"
emp1.emp_salary=9000

emp2.emp_id=102
emp2.emp_name="johny"
emp2.emp_salary=5000

print(type(emp1))

emp2.display_emplyoyee_details()
emp1.display_emplyoyee_details()

#calling staticmethod
res=Employee.display_company_name()
print(res)

