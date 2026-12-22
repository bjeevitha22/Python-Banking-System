# Banking Management System - Class Diagram

```mermaid
classDiagram

    class Account {
        <<abstract>>
        -name
        -account_number
        -__balance
        +deposit()
        +withdraw()
        +check_balance()
        +display_details()
        +transaction_history()
    }

    class SavingsAccount {
        +withdraw()
    }

    class CurrentAccount {
        +overdraft_limit
        +withdraw()
    }

    class Bank {
        -accounts
        +create_account()
        +find_account()
        +save_data()
        +load_data()
    }

    class Transaction {
        +transaction_type
        +amount
        +date
        +display()
    }

    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
    Bank o-- Account
    Account o-- Transaction
```
