from operations import (
    add_employee,
    view_employee,
    search_employee_by_id,
    update_employee,
    delete_employee_by_id,
)

while True:
    print("\n===== Employee Management CLI =====")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = int(input("Enter your choice :"))

    if choice == 1:
        add_employee()

    elif choice == 2:
        view_employee()

    elif choice == 3:
        emp_id = input("Enter employee id: ")
        search_employee_by_id(emp_id)

    elif choice == 4:
        emp_id = input("Enter employee id: ")
        update_employee(emp_id)

    elif choice == 5:
        emp_id = input("Enter employee id: ")
        delete_employee_by_id(emp_id)

    elif choice == 6:
        print("Exiting Employee management system!.GoodBye")
        break

    else:
        print("Invalid choice. Please eneter a value between 1 to 6")
