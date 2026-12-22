#This file stores transaction details such as deposit, withdrawal, amount and date.

from datetime import datetime
class Transaction:
    def __init__(self,transaction_type,amount):
        self.transaction_type=transaction_type
        self.amount=amount
        self.date=datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        
    def display(self):
        print(self.date, "|" ,self.transaction_type, "| Rs:" ,self.amount)
        
    def to_dict(self):
        return {
            "transaction type":self.transaction_type,
            "amount":self.amount,
            "date":self.date
        }