class Employee:
    #startic variable
    company_name:None

# Constructor used to call non static method
    def __init__(self):
        self.emp_id=None     # recomended to use None
        self.emp_name=None    # self- Assigns initial value to obj
        self.emp_salary=None

        #Non statics method to pass

    def display_emplyoyee_details(self):
        print("EMP ID:",self.emp_id)
        print("EMP Name:",self.emp_name)
        print("EMP Sal:",self.emp_salary)
        print("Company Name:",Employee.company_name)
        print("======================================")


 #static mentoth - creating & calling
    @staticmethod
    def display_company_name():
        return Employee.company_name

    #   class Employee:
    # static variable or class variable
    company_name = None
    company_location = None

    # constructor
    def __init__(self, id, name, salary):
        # non-static variable or instance variable
        self.emp_id = id
        self.emp_name = name
        self.emp_salary = salary

    # non-static method
    def display_employee_detail(self):
        print("Employee Id:", self.emp_id)
        print("Employee Name:", self.emp_name)
        print("Employee Salary:", self.emp_salary)
        print("Company Name:", Employee.company_name)
        print("--------------------------------------------")

    # static method - how to create and call it?
    @staticmethod
    def get_company_name():
        return Employee.company_name

    # @staticmethod
    # def get_company_details():
    #     return [Employee.company_name,Employee.company_location]

    def get_employee_detail_as_list(self):
        return [self.emp_id, self.emp_name, self.emp_salary, Employee.company_name]

    def get_employee_detail_as_dic(self):
        return {
            "id": self.emp_id,
            "name": self.emp_name
        }

    @staticmethod
    def get_employee_instance():
        emp=Employee(0,None,None)
        return emp


           



