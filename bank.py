
import json
import os

from savings_account import SavingsAccount
from current_account import CurrentAccount


class Bank:

    def __init__(self):
        self.accounts = {}
        self.filename = "bank_data.json"
        self.load_data()

    def create_account(self, name, account_number, account_type):

        if account_number in self.accounts:
            print("Account already exists!")
            return

        if account_type == "savings":
            account = SavingsAccount(name, account_number)

        elif account_type == "current":
            account = CurrentAccount(name, account_number)

        else:
            print("Invalid account type!")
            return

        self.accounts[account_number] = account
        self.save_data()

        print("Account created successfully!")

    def find_account(self, account_number):
        return self.accounts.get(account_number)

    def save_data(self):

        data = {}

        for number, account in self.accounts.items():

            if isinstance(account, SavingsAccount):
                account_type = "savings"
            else:
                account_type = "current"

            data[number] = {
                "name": account.name,
                "account_type": account_type,
                "balance": account.get_balance(),
                "transactions": [
                    transaction.to_dict()
                    for transaction in account.transactions
                ]
            }

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):

        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            for number, details in data.items():

                if details["account_type"] == "savings":
                    account = SavingsAccount(
                        details["name"], number, details["balance"]
                    )
                else:
                    account = CurrentAccount(
                        details["name"], number, details["balance"]
                    )

                for item in details["transactions"]:
                    from transaction import Transaction

                    transaction = Transaction(
                        item["transaction_type"],
                        item["amount"]
                    )
                    transaction.date = item["date"]
                    account.transactions.append(transaction)

                self.accounts[number] = account

        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Could not load bank data. Check bank_data.json.")
