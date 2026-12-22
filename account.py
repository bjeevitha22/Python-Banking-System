from abc import ABC, abstractmethod
from transaction import Transaction

class Account(ABC):

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        self.transactions = []

    def deposit(self, amount):

        if amount <= 0:
            print("Enter a valid amount!")
            return False

        self.__balance += amount

        transaction = Transaction("Deposit", amount)
        self.transactions.append(transaction)

        print("Amount deposited successfully!")
        return True

    @abstractmethod
    def withdraw(self, amount):
        pass

    def check_balance(self):
        print("Available Balance: Rs.", self.__balance)

    def get_balance(self):
        return self.__balance

    def _deduct(self, amount):
        self.__balance -= amount

    def add_transaction(self, transaction_type, amount):
        transaction = Transaction(transaction_type, amount)
        self.transactions.append(transaction)

    def display_details(self):

        print("\n----- ACCOUNT DETAILS -----")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Balance: Rs.", self.__balance)

    def transaction_history(self):

        print("\n----- TRANSACTION HISTORY -----")

        if not self.transactions:
            print("No transactions found.")

        else:
            for transaction in self.transactions:
                transaction.display()
