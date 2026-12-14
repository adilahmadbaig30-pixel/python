class Employee:
    def __init__(self, name, emp_id, basic_salary):
        self.name = name
        self.emp_id = emp_id
        self.basic_salary = basic_salary

    def calculate_allowance(self):
        allowance = self.basic_salary * 20 / 100
        return allowance

    def calculate_deduction(self):
        deduction = self.basic_salary * 10 / 100
        return deduction

    def calculate_salary(self):
        allowance = self.calculate_allowance()
        deduction = self.calculate_deduction()

        net_salary = self.basic_salary + allowance - deduction
        return net_salary

    def show_details(self):
        print("===== EMPLOYEE SALARY CARD =====")
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Basic Salary:", self.basic_salary)
        print("Allowance:", self.calculate_allowance())
        print("Deduction:", self.calculate_deduction())
        print("Net Salary:", self.calculate_salary())


# Create Object
emp1 = Employee("Adil", 101, 50000)

# Display Details
emp1.show_details()
