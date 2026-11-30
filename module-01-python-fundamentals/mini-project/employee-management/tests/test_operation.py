import unittest
from unittest.mock import patch

from operations import (
    add_employee,
    search_employee_by_id,
    delete_employee_by_id
)


class TestEmployeeOperations(unittest.TestCase):

    def test_add_employee(self):
        with patch("operations.load_employees", return_value=[]), \
             patch("operations.save_employees") as mock_save, \
             patch("builtins.input", side_effect=[
                 "Amit", "102", "24", "HR",
                 "Manager", "40000", "amit@gmail.com"
             ]):

            add_employee()

            mock_save.assert_called_once()

            employees = mock_save.call_args[0][0]

            self.assertEqual(len(employees), 1)
            self.assertEqual(employees[0]["name"], "Amit")

    def test_search_employee(self):
        employee = {
            "emp_id": "101",
            "name": "Rahul",
            "age": "22",
            "department": "IT",
            "designation": "Developer",
            "salary": "30000",
            "email": "rahul@gmail.com"
        }

        with patch("operations.load_employees", return_value=[employee]):
            with patch("builtins.print") as mock_print:
                search_employee_by_id("101")

                mock_print.assert_called()

    def test_delete_employee(self):
        employees = [
            {"emp_id": "101", "name": "Rahul"}
        ]

        with patch("operations.load_employees", return_value=employees), \
             patch("operations.save_employees") as mock_save:

            delete_employee_by_id("101")

            self.assertEqual(len(employees), 0)
            mock_save.assert_called_once()


if __name__ == "__main__":
    unittest.main()