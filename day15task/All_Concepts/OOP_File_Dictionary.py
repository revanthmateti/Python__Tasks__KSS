# Create Employee class
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


# Dictionary to store employees
employees = {}

n = int(input("Enter number of employees: "))

for i in range(n):

    name = input("\nEnter employee name: ")

    try:
        salary = float(input("Enter salary: "))

        if salary < 0:
            raise ValueError("Salary cannot be negative")

        emp = Employee(name, salary)

        employees[name] = emp

    except ValueError as e:
        print("Invalid salary:", e)


# Display all employees
print("\nEmployee Details:")

for name, emp in employees.items():
    emp.display()
    print()


# Save employees to file
with open("employees.txt", "w") as file:

    for name, emp in employees.items():
        file.write(name + " : " + str(emp.salary) + "\n")

print("Employee data saved successfully")
