
class TransactionStack:
    def __init__(self):
        self.stack = []

    def push(self, transaction):
        self.stack.append(transaction)
        print("Transaction added successfully.")

    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty.")
            return None

        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return None

        return self.stack[-1]

    def display(self):
        if len(self.stack) == 0:
            print("No transactions found.")
            return

        for transaction in self.stack:
            transaction.display_transaction()
            print("--------------------")


        
