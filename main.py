from bank import Bank

bank = Bank()

while True:

    print("\n================================")
    print("    BANKING MANAGEMENT SYSTEM")
    print("================================")

    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter your name: ")
        account_number = input("Enter account number: ")

        print("\nSelect Account Type")
        print("1. Savings Account")
        print("2. Current Account")

        account_choice = input("Enter choice: ")

        if account_choice == "1":
            account_type = "savings"

        elif account_choice == "2":
            account_type = "current"

        else:
            print("Invalid account type!")
            continue

        bank.create_account(
            name, account_number, account_type
        )

    elif choice == "2":

        account_number = input("Enter account number: ")

        account = bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            continue

        print("Welcome,", account.name)

        while True:

            print("\n--------- BANK MENU ---------")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Account Details")
            print("5. Transaction History")
            print("6. Logout")

            option = input("Enter your choice: ")

            if option in ["1", "2"]:

                try:
                    amount = float(input("Enter amount: "))

                    if option == "1":
                        success = account.deposit(amount)

                    else:
                        success = account.withdraw(amount)

                    bank.save_data()

                except ValueError:
                    print("Please enter a valid number!")

            elif option == "3":
                account.check_balance()

            elif option == "4":
                account.display_details()

            elif option == "5":
                account.transaction_history()

            elif option == "6":
                print("Logged out successfully!")
                break

            else:
                print("Invalid option!")

    elif choice == "3":

        print("Thank you for using our Banking System!")
        break

    else:
        print("Invalid choice!")