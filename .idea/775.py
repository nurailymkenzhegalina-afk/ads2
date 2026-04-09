from collections import deque


class BankAccount:
    def __init__(self, account_number, username, balance):
        self.account_number = account_number
        self.username = username
        self.balance = balance

    def __str__(self):
        return f"{self.account_number} | {self.username} | Balance: {self.balance}"


accounts = []
transaction_history = []
bill_queue = deque()
account_requests = deque()

physical_accounts = [
    BankAccount("ACC001", "Ali", 150000),
    BankAccount("ACC002", "Sara", 220000),
    BankAccount("ACC003", "John", 180000)
]


def find_account(username):
    for account in accounts:
        if account.username.lower() == username.lower():
            return account
    return None


def add_account():
    account_number = input("Enter account number: ")
    username = input("Enter username: ")
    balance = float(input("Enter balance: "))
    account = BankAccount(account_number, username, balance)
    accounts.append(account)
    print("Account added successfully")


def display_accounts():
    if not accounts:
        print("No accounts found")
        return
    print("Accounts List:")
    for i, account in enumerate(accounts, 1):
        print(f"{i}. {account}")


def search_account():
    username = input("Enter username to search: ")
    account = find_account(username)
    if account:
        print(account)
    else:
        print("Account not found")


def deposit_money():
    username = input("Enter username: ")
    account = find_account(username)
    if not account:
        print("Account not found")
        return

    amount = float(input("Deposit amount: "))
    account.balance += amount
    action = f"Deposit {amount} to {account.username}"
    transaction_history.append(action)
    print(f"New balance: {account.balance}")


def withdraw_money():
    username = input("Enter username: ")
    account = find_account(username)
    if not account:
        print("Account not found")
        return

    amount = float(input("Withdraw amount: "))
    if amount > account.balance:
        print("Insufficient balance")
        return

    account.balance -= amount
    action = f"Withdraw {amount} from {account.username}"
    transaction_history.append(action)
    print(f"New balance: {account.balance}")


def add_bill_payment():
    bill_name = input("Enter bill name: ")
    bill_queue.append(bill_name)
    transaction_history.append(f"Bill payment added: {bill_name}")
    print(f"Added: {bill_name}")


def process_bill_payment():
    if not bill_queue:
        print("No bills in queue")
        return
    bill = bill_queue.popleft()
    transaction_history.append(f"Processed bill payment: {bill}")
    print(f"Processing: {bill}")


def display_bill_queue():
    if not bill_queue:
        print("Bill queue is empty")
        return
    print("Bill Queue:")
    for bill in bill_queue:
        print(bill)


def add_account_request():
    account_number = input("Enter requested account number: ")
    username = input("Enter username: ")
    balance = float(input("Enter initial balance: "))
    account_requests.append((account_number, username, balance))
    print("Account request added")


def process_account_request():
    if not account_requests:
        print("No pending requests")
        return

    account_number, username, balance = account_requests.popleft()
    new_account = BankAccount(account_number, username, balance)
    accounts.append(new_account)
    print(f"Request processed. Account created for {username}")


def display_account_requests():
    if not account_requests:
        print("No pending requests")
        return
    print("Pending Requests:")
    for req in account_requests:
        print(f"{req[0]} | {req[1]} | Balance: {req[2]}")


def show_last_transaction():
    if not transaction_history:
        print("No transactions")
        return
    print("Last transaction:", transaction_history[-1])


def undo_last_transaction():
    if not transaction_history:
        print("No transactions to undo")
        return
    removed = transaction_history.pop()
    print("Undo ->", removed, "removed")


def display_all_transactions():
    if not transaction_history:
        print("No transaction history")
        return
    print("Transaction History:")
    for t in reversed(transaction_history):
        print(t)


def show_physical_accounts():
    print("Physical Data Structure: Array BankAccount[3]")
    for account in physical_accounts:
        print(account)


def atm_menu():
    while True:
        print("\nATM Menu")
        print("1 - Balance enquiry")
        print("2 - Withdraw")
        print("3 - Back")

        choice = input("Choose: ")

        if choice == "1":
            username = input("Enter username: ")
            account = find_account(username)
            if account:
                print(f"Balance: {account.balance}")
            else:
                print("Account not found")

        elif choice == "2":
            withdraw_money()

        elif choice == "3":
            break

        else:
            print("Invalid choice")


def bank_menu():
    while True:
        print("\nBank Menu")
        print("1 - Submit account opening request")
        print("2 - Deposit money")
        print("3 - Withdraw money")
        print("4 - Add bill payment request")
        print("5 - Back")

        choice = input("Choose: ")

        if choice == "1":
            add_account_request()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            add_bill_payment()
        elif choice == "5":
            break
        else:
            print("Invalid choice")


def admin_menu():
    while True:
        print("\nAdmin Menu")
        print("1 - View pending account requests")
        print("2 - Process account request")
        print("3 - View bill payment queue")
        print("4 - Process next bill payment")
        print("5 - Display all accounts")
        print("6 - Show last transaction")
        print("7 - Undo last transaction")
        print("8 - Display transaction history")
        print("9 - Show physical accounts array")
        print("10 - Back")

        choice = input("Choose: ")

        if choice == "1":
            display_account_requests()
        elif choice == "2":
            process_account_request()
        elif choice == "3":
            display_bill_queue()
        elif choice == "4":
            process_bill_payment()
        elif choice == "5":
            display_accounts()
        elif choice == "6":
            show_last_transaction()
        elif choice == "7":
            undo_last_transaction()
        elif choice == "8":
            display_all_transactions()
        elif choice == "9":
            show_physical_accounts()
        elif choice == "10":
            break
        else:
            print("Invalid choice")


def main():
    accounts.append(BankAccount("A1001", "Ali", 150000))
    accounts.append(BankAccount("A1002", "Sara", 220000))

    while True:
        print("\nMini Banking Menu")
        print("1 - Enter Bank")
        print("2 - Enter ATM")
        print("3 - Admin Area")
        print("4 - Search account by username")
        print("5 - Add new account directly")
        print("6 - Exit")

        choice = input("Choose: ")

        if choice == "1":
            bank_menu()
        elif choice == "2":
            atm_menu()
        elif choice == "3":
            admin_menu()
        elif choice == "4":
            search_account()
        elif choice == "5":
            add_account()
        elif choice == "6":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()