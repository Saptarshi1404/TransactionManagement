
class TransactionHistory:
    def __init__(self):
        self.successful_transactions = []
        self.rejected_transactions = []

    def add_successful(self, transaction):
        self.successful_transactions.append(transaction)

    def add_rejected(self, transaction, reason):
        self.rejected_transactions.append({
            "transaction": transaction,
            "reason": reason
        })

    def display_successful(self):
        print("\n===== SUCCESSFUL TRANSACTIONS =====")

        if not self.successful_transactions:
            print("No successful transactions.")
            return

        for transaction in self.successful_transactions:
            transaction.display_transaction()
            print("--------------------")

    def display_rejected(self):
        print("\n===== REJECTED TRANSACTIONS =====")

        if not self.rejected_transactions:
            print("No rejected transactions.")
            return

        for record in self.rejected_transactions:
            record["transaction"].display_transaction()
            print("Reason:", record["reason"])
            print("--------------------")
