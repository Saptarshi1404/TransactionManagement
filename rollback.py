
class SelectiveRollback:
    def __init__(self, accounts, stack, history, manager):
        self.accounts = accounts
        self.stack = stack
        self.history = history
        self.manager = manager

    def get_dependencies(self, selected):
        involved_accounts = {
            selected.from_account,
            selected.to_account
        }

        involved_accounts.discard(None)

        dependencies = []

        transactions = self.stack.stack
        index = transactions.index(selected)

        for transaction in transactions[index + 1:]:
            transaction_accounts = {
                transaction.from_account,
                transaction.to_account
            }

            if involved_accounts.intersection(transaction_accounts):
                dependencies.append(transaction)

            involved_accounts.update(transaction_accounts)
            involved_accounts.discard(None)

        return dependencies

    def reverse(self, transaction, balances):
        amount = transaction.amount

        if transaction.transaction_type == "Deposit":
            balances[transaction.to_account] -= amount

        elif transaction.transaction_type == "Withdraw":
            balances[transaction.from_account] += amount

        elif transaction.transaction_type == "Transfer":
            balances[transaction.from_account] += amount
            balances[transaction.to_account] -= amount

    def replay(self, transaction, balances, daily_usage):
        amount = transaction.amount
        transaction_type = transaction.transaction_type

        sender = transaction.from_account
        receiver = transaction.to_account

        if amount <= 0:
            return False, "Invalid amount"

        if transaction_type in ["Withdraw", "Transfer"]:
            if sender not in balances:
                return False, "Sender account not found"

            if balances[sender] - amount < self.manager.minimum_balance:
                return False, "Minimum balance violation"

            key = (sender, transaction.date_time.date())
            used = daily_usage.get(key, 0)

            if used + amount > self.manager.daily_limit:
                return False, "Daily withdrawal limit exceeded"

            daily_usage[key] = used + amount

        if transaction_type == "Deposit":
            if receiver not in balances:
                return False, "Receiver account not found"

            balances[receiver] += amount

        elif transaction_type == "Withdraw":
            balances[sender] -= amount

        elif transaction_type == "Transfer":
            if receiver not in balances:
                return False, "Receiver account not found"

            balances[sender] -= amount
            balances[receiver] += amount

        return True, "Valid"

    def rollback(self, transaction_id):
        transactions = self.stack.stack

        selected = None

        for transaction in transactions:
            if transaction.transaction_id == transaction_id:
                selected = transaction
                break

        if selected is None:
            print("Transaction not found.")
            return False

        index = transactions.index(selected)

        later_transactions = transactions[index + 1:]

        dependencies = self.get_dependencies(selected)

        print("\n===== TRANSACTION DEPENDENCIES =====")

        if dependencies:
            for transaction in dependencies:
                print(transaction.transaction_id)
        else:
            print("No direct account dependencies found.")

        balances = {
            number: account.balance
            for number, account in self.accounts.items()
        }

        for transaction in reversed(transactions[index:]):
            self.reverse(transaction, balances)

        daily_usage = {}

        for transaction in transactions[:index]:
            if transaction.transaction_type in ["Withdraw", "Transfer"]:
                key = (
                    transaction.from_account,
                    transaction.date_time.date()
                )
                daily_usage[key] = (
                    daily_usage.get(key, 0) + transaction.amount
                )

        for transaction in later_transactions:
            valid, reason = self.replay(
                transaction, balances, daily_usage
            )

            if not valid:
                print("\nRollback rejected!")
                print("Reason:", reason)
                print("Original balances remain unchanged.")
                return False

        for number, balance in balances.items():
            self.accounts[number].balance = balance

        transactions.pop(index)

        self.history.successful_transactions.remove(selected)

        self.manager.daily_withdrawals = daily_usage

        print("\nRollback successful!")
        print("Cancelled transaction:", transaction_id)
        print("Remaining transactions replayed successfully.")

        return True
