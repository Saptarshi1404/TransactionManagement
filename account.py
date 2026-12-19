class Account:
    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def display_account(self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.name)
        print("Balance: Rs.", self.balance)