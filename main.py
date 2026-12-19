
from account import Account
from transaction import Transaction, TransactionManager
from transaction_stack import TransactionStack
from history import TransactionHistory
from rollback import SelectiveRollback


accounts = {}

stack = TransactionStack()

history = TransactionHistory()

manager = TransactionManager(accounts, stack, history)

rollback_system = SelectiveRollback(
    accounts, stack, history, manager
)

def create_account():
    account_number = input("Enter account number: ")

    if account_number in accounts:
        print("Account already exists!")
        return

    name = input("Enter account holder name: ")

    try:
        balance = float(input("Enter initial balance: "))

        if balance < manager.minimum_balance:
            print("Initial balance must be at least Rs. 500.")
            return

        accounts[account_number] = Account(
            account_number, name, balance
        )

        print("Account created successfully!")

    except ValueError:
        print("Please enter a valid balance.")

def display_balances():
    print("\n===== ACCOUNT BALANCES =====")

    if not accounts:
        print("No accounts available.")
        return

    for account in accounts.values():
        account.display_account()
        print("--------------------")

def perform_transaction():
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Transfer")

    choice = input("Enter your choice: ")

    try:
        amount = float(input("Enter amount: "))

        if choice == "1":
            account = input("Enter account number: ")

            manager.process_transaction(
                "Deposit", None, account, amount
            )

        elif choice == "2":
            account = input("Enter account number: ")

            manager.process_transaction(
                "Withdraw", account, None, amount
            )

        elif choice == "3":
            sender = input("Enter sender account: ")
            receiver = input("Enter receiver account: ")

            manager.process_transaction(
                "Transfer", sender, receiver, amount
            )

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a valid amount.")

def main():
    while True:
        print("\n================================")
        print(" TRANSACTION MANAGEMENT SYSTEM ")
        print("================================")

        print("1. Create Account")
        print("2. Deposit / Withdraw / Transfer")
        print("3. Undo Last Transaction")
        print("4. Selective Rollback")
        print("5. Display Account Balances")
        print("6. Successful Transaction History")
        print("7. Rejected Transaction History")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            create_account()

        elif choice == "2":
            perform_transaction()

        elif choice == "3":
            manager.undo_transaction()

        elif choice == "4":
            transaction_id = input(
                "Enter transaction ID to cancel: "
            )
            rollback_system.rollback(transaction_id)

        elif choice == "5":
            display_balances()

        elif choice == "6":
            history.display_successful()

        elif choice == "7":
            history.display_rejected()

        elif choice == "8":
            print("Thank you for using our system!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
