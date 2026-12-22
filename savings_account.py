from account import Account

class SavingsAccount(Account):
    def withdraw(self,amount):
        if amount<=0:
            print("Enter a valid amount!")
        elif amount>self.get_balance():
            print("Insufficient balance!")
        else:
            self._Account_balance -=amount
            self.add_transaction("Withdrawal",amount)
            print("Savings account withdrawal successful!")
            return True
        False
        