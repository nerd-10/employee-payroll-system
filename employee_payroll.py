
import json
#class Employee
class Employee:
    def __init__(self, emp_id, name, department):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.__salary = 0  # Private attribute
    
    def set_salary(self, amount):
        if amount > 0:
            self.__salary = amount
    
    def get_salary(self):
        return self.__salary
    
    def display_info(self):
        print(f"\nEmployee ID: {self.emp_id}")
        print(f"\nName: {self.name}")
        print(f"\nDepartment: {self.department}")
        print(f"\nSalary: {self.__salary:.2f}")
        print("\n-----------------------")
    
    #JSON representation of Employee
    #converting objects to dictionary
    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "hourly_wage": None,
            "hours_worked": None,
            "salary": self.get_salary(),
            "type": "Employee"
        }

#Inheritance two types of employee: Fulltime and Parttime
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, monthly_salary):
        super().__init__(emp_id, name, department)
        self.set_salary(monthly_salary)

    #converting objects to dictionary
    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "hourly_wage": None,
            "hours_worked": None,
            "salary": self.get_salary(),
            "type": "FullTimeEmployee"
        }


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_wage, hours_worked):
        super().__init__(emp_id, name, department)
        self.__hourly_wage = hourly_wage
        self.__hours_worked = hours_worked
        #self.set_salary(hourly_wage * hours_worked)
        self.calculate_salary()
    
    def calculate_salary(self):
        total_salary = self.__hourly_wage * self.__hours_worked
        self.set_salary(total_salary)

    #converting objects to dictionary
    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "hourly_wage": self.__hourly_wage,
            "hours_worked": self.__hours_worked,
            "salary": self.get_salary(),
            "type": "PartTimeEmployee"
        }


#Emplyee Manager
class EmployeeManager():
    def __init__(self):
        self.employees = []
        self.load_from_json_file()

    def add_fulltime_employee(self):
        emp_id = int(input("\nEnter Employee ID: "))
        name = input("\nEnter Employee Name: ")
        department = input("\nEnter Department: ")
        while True:
            try:
                monthly_salary = float(input("\nEnter Monthly Salary: "))
                if monthly_salary <= 0:
                    print("\nSalary must be positive. Please try again.")
                    continue
                break
            except ValueError:
                print("\nInvalid input. Please enter a numeric value for salary.")
        
        #object creation for fulltime employee
        new_emp = FullTimeEmployee(emp_id, name, department, monthly_salary)
        #store the employee in the list
        self.employees.append(new_emp)

        #call save to json method
        self.save_to_json_file()

        print("\nFull-time employee added successfully.")

        new_emp.display_info()

    def add_parttime_employee(self):
        emp_id = int(input("\nEnter Employee ID: "))
        name = input("\nEnter Employee Name: ")
        department = input("\nEnter Department: ")
        while True:
            try:
                hourly_wage = float(input("\nEnter Hourly Wage: "))
                if hourly_wage <= 0:
                    print("\nHourly wage must be positive. Please try again.")
                    continue
                hours_worked = float(input("\nEnter Hours Worked: "))
                if hours_worked < 0:
                    print("\nHours worked cannot be negative. Please try again.")
                    continue
                break
            except ValueError:
                print("\nInvalid input. Please enter numeric values for wage and hours.")
        
        #object creation for parttime employee
        new_emp = PartTimeEmployee(emp_id, name, department, hourly_wage, hours_worked)
        #store the employee in the list
        self.employees.append(new_emp)
        print("\nPart-time employee added successfully.")

        #call save to json method
        self.save_to_json_file()

        new_emp.display_info()

    def display_all_employees(self):
        if not self.employees:
            print("\n No Employees to be Display")
        else:
            print("\n Employee List: ")
            for i in self.employees:
                print(f"Employee ID: {i.emp_id}")
                print(f"Name: {i.name}")
                print(f"Department: {i.department}")    
                print(f"Salary: {i.get_salary(): .2f}")
                #get the class name
                i_type = i.__class__.__name__
                print(f"Employee Type: {i_type}")
                print("\n-----------------------")

    def calculate_total_payroll(self):
        #total_payroll = sum(emp.get_salary() for emp in self.employees)
        #print(f"\nTotal Payroll Amount: {total_payroll: .2f}")
        total_payroll = 0.0
        for emp in self.employees:
            total_payroll += emp.get_salary()
        print(f"\n Total Payroll Amount: {total_payroll: .2f}")
        print("\n-----------------------")

#save employees to JSON file
    def save_to_json_file(self):
        data = [emp.to_dict() for emp in self.employees] #list comprehension

        with open("employees.json", "w") as json_file:
            json.dump(data, json_file, indent=4)
        
        print("\n Employees data saved to employees.json file successfully.")
#loading the employees from JSON file
    def load_from_json_file(self):
        try:
            with open("employees.json", "r") as f:
                data = json.load(f)
            
            #reset the employees list to check for duplicates
            self.employees = []

            for emp in data:
                if emp["type"] == "FullTimeEmployee":
                    obj = FullTimeEmployee(
                        emp["emp_id"],
                        emp["name"],
                        emp["department"],
                        emp["salary"]
                    )
                elif emp["type"] == "PartTimeEmployee":
                    obj = PartTimeEmployee(
                        emp["emp_id"],
                        emp["name"],
                        emp["department"],
                        emp["hourly_wage"],
                        emp["hours_worked"]
                    )
                else:
                    continue
                self.employees.append(obj)
        except FileNotFoundError:
            print("\n No existing employee data found.")
    #display Menu
    def menu(self):
        while True:
            print("\n The Employee payroll system")
            print("\n 1. Add Full-Time Employee")
            print("\n 2. Add Part-time Employee")
            print("\n 3. Display all Emplyees")
            print("\n 4. Calculate Total Payroll")
            print("\n 5. Exit")

            #try:
            choice = input("\n Enter your choice (1-5): ")
            #except ValueError:
                #print("\n Invalid input. Please enter a number between 1 and 5.")

            if choice =="1":
                self.add_fulltime_employee()
            elif choice =="2":
                self.add_parttime_employee()
            elif choice =="3":
                self.display_all_employees()
            elif choice=="4":
                self.calculate_total_payroll()
            elif choice=="5":
                print("\n Exiting the program")
                break
            else:
                print("\n Invalid choice. Please try again.")



o = EmployeeManager()
o.menu()
    
