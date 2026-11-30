from storage import load_employees, save_employees
from logger import get_logger

# adding an employee


def add_employee():
    employees = load_employees()
    name = input("Enter employee name: ")
    emp_id = input("Enter employee ID: ")
    age = input("Enter employee age: ")
    department = input("Enter employee department: ")
    designation = input("Enter employee designation: ")
    salary = input("Enter employee salary: ")
    email = input("Enter employee email: ")

    if not emp_id:
        print("Employee ID is required.")
        get_logger().info("Employee ID is required")
        return

    if any(emp["emp_id"] == emp_id for emp in employees):
        print("Employee with this ID already exists.")
        get_logger().info("Employee with this ID already exists")
        return

    employee = {
        "name": name,
        "emp_id": emp_id,
        "age": age,
        "department": department,
        "designation": designation,
        "salary": salary,
        "email": email,
    }

    employees.append(employee)
    save_employees(employees)
    print("Employee added successfully.")
    get_logger().info("Employee added successfully")


# viewing all employees
def view_employee():
    employees = load_employees()
    if not employees:
        print("No employees found.")
        get_logger().warning("No employees found")
        return

    for emp in employees:
        print(
            f"ID: {emp['emp_id']}, Name: {emp['name']}, Age: {emp['age']}, "
            f"Department: {emp['department']}, Designation: {emp['designation']}, "
            f"Salary: {emp['salary']}, Email: {emp['email']}"
        )


# search emp by id
def search_employee_by_id(emp_id):
    employees = load_employees()
    employee = next((emp for emp in employees if emp["emp_id"] == emp_id), None)
    if employee:
        print(
            f"ID: {employee['emp_id']}, Name: {employee['name']}, Age: {employee['age']}, "
            f"Department: {employee['department']}, Designation: {employee['designation']}, "
            f"Salary: {employee['salary']}, Email: {employee['email']}"
        )
    else:
        print("Employee not found.")
        get_logger().warning("Employee not found")


# update employee
def update_employee(emp_id):
    employees = load_employees()
    employee = next((emp for emp in employees if emp["emp_id"] == emp_id), None)
    if not employee:
        print("Employee not found.")
        get_logger().warning("Employee not found")
        return
    else:
        print("Leave a field blank to keep the current value.")
        name = (
            input(f"Enter new name (current: {employee['name']}): ") or employee["name"]
        )
        age = input(f"Enter new age (current: {employee['age']}): ") or employee["age"]
        department = (
            input(f"Enter new department (current: {employee['department']}): ")
            or employee["department"]
        )
        designation = (
            input(f"Enter new designation (current: {employee['designation']}): ")
            or employee["designation"]
        )
        salary = (
            input(f"Enter new salary (current: {employee['salary']}): ")
            or employee["salary"]
        )
        email = (
            input(f"Enter new email (current: {employee['email']}): ")
            or employee["email"]
        )

        employee.update(
            {
                "name": name or employee["name"],
                "age": age or employee["age"],
                "department": department or employee["department"],
                "designation": designation or employee["designation"],
                "salary": salary or employee["salary"],
                "email": email or employee["email"],
            }
        )

        save_employees(employees)
        print("Employee updated successfully.")
        get_logger().info("Employee updated successfully")


# delete employee
def delete_employee_by_id(emp_id):
    employees = load_employees()
    employee = next((emp for emp in employees if emp["emp_id"] == emp_id), None)
    if not employee:
        print("Employee not found")
        get_logger().warning("Employee not found")
        return
    employees.remove(employee)

    save_employees(employees)
    print("Employee deleted successfully")
    get_logger().info("Employee deleted successfully")
