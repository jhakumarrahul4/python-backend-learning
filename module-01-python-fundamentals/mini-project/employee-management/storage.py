import json


def load_employees():
    try:
        with open("data/employees.json", "r") as file:
            employees = json.load(file)
    except FileNotFoundError:
        print("No employee data found. Starting with an empty list.")
        employees = []
    except json.JSONDecodeError:
        print("Error decoding JSON. Starting with an empty list.")
        employees = []
    return employees


def save_employees(employees):
    try:
        with open("data/employees.json", "w") as file:
            json.dump(employees, file, indent=4)
    except Exception as e:
        print(f"Error saving employees: {e}")
