
from datetime import datetime


class Transaction:
    def __init__(self, transaction_id, transaction_type,
                 from_account, to_account, amount):

        self.transaction_id = transaction_id
        self.transaction_type = transaction_type
        self.from_account = from_account
        self.to_account = to_account
        self.amount = amount
        self.date_time = datetime.now()

    def display_transaction(self):
        print("Transaction ID:", self.transaction_id)
        print("Type:", self.transaction_type)
        print("From Account:", self.from_account)
        print("To Account:", self.to_account)
        print("Amount: Rs.", self.amount)
        print("Date:", self.date_time)

class TransactionManager:
    def __init__(self, accounts, stack, history):
        self.accounts = accounts
        self.stack = stack
        self.history = history

        self.minimum_balance = 500
        self.daily_limit = 10000
        self.daily_withdrawals = {}

        self.transaction_count = 0

    def process_transaction(self, transaction_type,
                            from_account, to_account, amount):

        self.transaction_count += 1

        transaction = Transaction(
            "T" + str(self.transaction_count),
            transaction_type,
            from_account,
            to_account,
            amount
        )

        if amount <= 0:
            self.history.add_rejected(
                transaction, "Amount must be positive"
            )
            print("Transaction rejected.")
            return False

        sender = self.accounts.get(from_account) if from_account else None
        receiver = self.accounts.get(to_account) if to_account else None

        if from_account and sender is None:
            self.history.add_rejected(
                transaction, "Sender account not found"
            )
            print("Transaction rejected.")
            return False

        if to_account and receiver is None:
            self.history.add_rejected(
                transaction, "Receiver account not found"
            )
            print("Transaction rejected.")
            return False

        if transaction_type in ["Withdraw", "Transfer"]:
            if sender.balance - amount < self.minimum_balance:
                self.history.add_rejected(
                    transaction, "Minimum balance violation"
                )
                print("Transaction rejected.")
                return False

            from datetime import date
            today = date.today()
            key = (from_account, today)

            used = self.daily_withdrawals.get(key, 0)

            if used + amount > self.daily_limit:
                self.history.add_rejected(
                    transaction, "Daily withdrawal limit exceeded"
                )
                print("Transaction rejected.")
                return False

        if transaction_type == "Deposit":
            receiver.balance += amount

        elif transaction_type == "Withdraw":
            sender.balance -= amount

        elif transaction_type == "Transfer":
            sender.balance -= amount
            receiver.balance += amount

        else:
            self.history.add_rejected(
                transaction, "Invalid transaction type"
            )
            print("Transaction rejected.")
            return False

        if transaction_type in ["Withdraw", "Transfer"]:
            self.daily_withdrawals[key] = used + amount

        self.stack.push(transaction)
        self.history.add_successful(transaction)

        print("Transaction successful!")
        return True

    def undo_transaction(self):
        if len(self.stack.stack) == 0:
            print("No transaction available to undo.")
            return False

        transaction = self.stack.pop()

        amount = transaction.amount
        transaction_type = transaction.transaction_type

        if transaction_type == "Deposit":
            account = self.accounts[transaction.to_account]
            account.balance -= amount

        elif transaction_type == "Withdraw":
            account = self.accounts[transaction.from_account]
            account.balance += amount

        elif transaction_type == "Transfer":
            sender = self.accounts[transaction.from_account]
            receiver = self.accounts[transaction.to_account]

            sender.balance += amount
            receiver.balance -= amount

        if transaction_type in ["Withdraw", "Transfer"]:
            from datetime import date
            key = (transaction.from_account, date.today())
            self.daily_withdrawals[key] -= amount

        self.history.successful_transactions.remove(transaction)

        print("Transaction", transaction.transaction_id, "undone successfully.")
        return True
