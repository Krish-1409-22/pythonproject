import json
import os

FILE = "bank_data.json"

def load_data():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def create_account():
    data = load_data()
    acc_no = input("Enter Account Number: ")

    if acc_no in data:
        print("Account already exists!")
        return

    name = input("Enter Name: ")
    password = input("Set Password: ")
    balance = float(input("Enter Initial Balance: "))

    data[acc_no] = {
        "name": name,
        "password": password,
        "balance": balance
    }

    save_data(data)
    print("Account created successfully!")

def login():
    data = load_data()
    acc_no = input("Enter Account Number: ")
    password = input("Enter Password: ")

    if acc_no in data and data[acc_no]["password"] == password:
        print("Login Successful!")
        transaction_menu(acc_no)
    else:
        print("Invalid credentials!")

def transaction_menu(acc_no):
    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Balance\n4. Logout")
        choice = input("Enter choice: ")

        if choice == "1":
            deposit(acc_no)
        elif choice == "2":
            withdraw(acc_no)
        elif choice == "3":
            check_balance(acc_no)
        elif choice == "4":
            print("Logged out successfully!")
            break
        else:
            print("Invalid choice!")

def deposit(acc_no):
    data = load_data()
    amount = float(input("Enter amount to deposit: "))
    data[acc_no]["balance"] += amount
    save_data(data)
    print("Deposit successful!")

def withdraw(acc_no):
    data = load_data()
    amount = float(input("Enter amount to withdraw: "))

    if data[acc_no]["balance"] >= amount:
        data[acc_no]["balance"] -= amount
        save_data(data)
        print("Withdrawal successful!")
    else:
        print("Insufficient balance!")

def check_balance(acc_no):
    data = load_data()
    print("Current Balance:", data[acc_no]["balance"])

def main():
    while True:
        print("\n--- SMART BANK SYSTEM ---")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Thank you! Visit again.")
            break
        else:
            print("Invalid choice!")

main()