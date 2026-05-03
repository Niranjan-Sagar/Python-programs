# Import json module to store data permanently in file
import json
import os

# Bank class
class Bank:

    def __init__(self):
        # File name where accounts will be stored
        self.filename = "accounts.json"
        self.accounts = self.load_data()

    # Load data from file when program starts
    def load_data(self):
        # If file exists, read data
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)
        else:
            # If file does not exist, return empty dictionary
            return {}

    # Save data to file
    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump(self.accounts, file, indent=4)

    # Create new account
    def create_account(self):
        acc_no = input("Enter Account Number: ")

        # Check if account already exists
        if acc_no in self.accounts:
            print("Account already exists!")
            return

        name = input("Enter Name: ")
        password = input("Set Password: ")

        try:
            balance = float(input("Enter Initial Balance: "))
        except ValueError:
            print("Invalid amount!")
            return

        # Store account details in dictionary
        self.accounts[acc_no] = {
            "name": name,
            "password": password,
            "balance": balance,
            "transactions": []
        }

        self.save_data()  # Save to file
        print("Account Created Successfully!")

    # Login check
    def login(self):
        acc_no = input("Enter Account Number: ")
        password = input("Enter Password: ")

        if acc_no in self.accounts and self.accounts[acc_no]["password"] == password:
            print("Login Successful!")
            return acc_no
        else:
            print("Invalid Account Number or Password")
            return None

    # Deposit money
    def deposit(self, acc_no):
        try:
            amount = float(input("Enter Deposit Amount: "))
        except ValueError:
            print("Invalid amount!")
            return

        self.accounts[acc_no]["balance"] += amount
        self.accounts[acc_no]["transactions"].append(f"Deposited {amount}")
        self.save_data()
        print("Amount Deposited Successfully!")

    # Withdraw money
    def withdraw(self, acc_no):
        try:
            amount = float(input("Enter Withdraw Amount: "))
        except ValueError:
            print("Invalid amount!")
            return

        if self.accounts[acc_no]["balance"] >= amount:
            self.accounts[acc_no]["balance"] -= amount
            self.accounts[acc_no]["transactions"].append(f"Withdrew {amount}")
            self.save_data()
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance!")

    # Check balance
    def check_balance(self, acc_no):
        print("Current Balance:", self.accounts[acc_no]["balance"])

    # View transaction history
    def view_transactions(self, acc_no):
        print("Transaction History:")
        for t in self.accounts[acc_no]["transactions"]:
            print("-", t)


# ---------------- MAIN PROGRAM ---------------- #

bank = Bank()

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        bank.create_account()

    elif choice == "2":
        user = bank.login()

        # If login successful
        if user:
            while True:
                print("\n--- Customer Menu ---")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. View Transactions")
                print("5. Logout")

                option = input("Enter Option: ")

                if option == "1":
                    bank.deposit(user)
                elif option == "2":
                    bank.withdraw(user)
                elif option == "3":
                    bank.check_balance(user)
                elif option == "4":
                    bank.view_transactions(user)
                elif option == "5":
                    print("Logged Out Successfully!")
                    break
                else:
                    print("Invalid Option!")

    elif choice == "3":
        print("Thank You for Using Banking System!")
        break

    else:
        print("Invalid Choice!")