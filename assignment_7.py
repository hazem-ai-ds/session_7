from abc import ABC, abstractmethod


class Account(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass


class BankAccount(Account):

    bank_name = "bankmasr"
    total_accounts = 0

    def __init__(self, account_number, owner_name, balance):
        BankAccount.validate_account_number(account_number)
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
        BankAccount.total_accounts += 1

    def display_info(self):
        print(self.account_number)
        print(self.owner_name)
        print(self.balance)

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):

        if isinstance(value, (int, float)):
            if value < 0:
                raise ValueError("number cannot be negative")

        else:
            raise ValueError("must be number (int or float)")

        self.__balance = value

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("must be higher than 0")

        self.__balance += amount

        print("Deposit successful")
        print("New balance:", self.balance)

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("must be higher than 0")

        if amount > self.__balance:
            raise ValueError("must be less than balance")

        self.__balance -= amount

        print("Withdraw successful")
        print("New balance:", self.balance)

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):
      cls.bank_name = new_name

    @staticmethod
    def validate_account_number(account_number):

        if len(account_number) != 10:
            raise ValueError("must be 10 num")

        if not account_number.isdigit():
            raise ValueError("must be digit")



account1 = BankAccount("1234567890", "Ahmed", 5000)
account2 = BankAccount("1122448866", "hazem", 4000)
account3 = BankAccount("0022334455", "aya", 3000)

account2.deposit(500)

account3.withdraw(1000)

account1.display_info()
account2.display_info()
account3.display_info()

print(BankAccount.get_total_accounts())

BankAccount.change_bank_name("New Bank")
print(BankAccount.bank_name)

try:
    account4 = BankAccount("12345678", "Omar", 2000)
except ValueError as e:
    print(e)

try:
    account4 = BankAccount("1234567891", "Omar", -500)
except ValueError as e:
    print(e)

try:
    account5 = BankAccount("1234567892", "Mona", "hello")
except ValueError as e:
    print(e)

try:
    account1.deposit(-100)
except ValueError as e:
    print(e)

try:
    account1.withdraw(10000)
except ValueError as e:
    print(e)

try:
    test = Account()
except TypeError as e:
    print(e)
