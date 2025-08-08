class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self):
        amount = float(input("Enter your deposit amount: "))
        self.balance = self.balance+ amount
    def withdraw(self):
        amount = float(input("Enter your withdraw amount: "))
        if amount < self.balance:
            self.balance = self.balance - amount
        else:
            return "You don't have enough money in your account."
    def get_balance(self):
        return self.balance


account1 = BankAccount(11236334,0)
print(account1.get_balance())
print(account1.deposit())
print(account1.get_balance())
print(account1.withdraw())
print(account1.get_balance())

