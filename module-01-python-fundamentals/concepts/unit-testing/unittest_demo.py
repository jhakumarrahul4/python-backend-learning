import unittest
from calculator import add, sub, multiply
from bank_account import BankAccount


class TestCalculator(unittest.TestCase):

    def test_add(self):
        result = add(5, 6)
        self.assertEqual(result, 11)

    def test_sub(self):
        result = sub(6, 5)
        self.assertEqual(result, 1)

    def test_mul(self):
        result = multiply(5, 6)
        self.assertEqual(result, 30)

class TestBankAccount(unittest.TestCase):

    #Runs before every test
    def setUp(self):
        print("\nSetting up test")
        self.account=BankAccount(1000)

    #Runs after every test
    def tearDown(self):
        print("\nCleaning up test")
        self.account=None

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.balance,1500)

    def test_withdraw(self):
        self.account.withdraw(200)
        self.assertEqual(self.account.balance,800)

if __name__=="__main__":
    unittest.main()

