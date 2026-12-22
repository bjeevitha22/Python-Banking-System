from account import Account

class CurrentAccount(Account):
    def __init__(self,name,account_number,balance=0):
        super().__init__(name,account_number,balance)
        self.overdraft_linit=5000
        
    def withdraw(self,amount):
        available=self.get_balance()+self.overdraft_limit
        if amount<=0:
            print("Enter a valid amount!")
        elif amount>available:
            print("Overdraft limit exceeded!")
        else:
            self._Account__balance-=amount
            self.add_transaction("Withdrawal",amount)
            print("Current account withdrawal successful!")
            return True
        return False