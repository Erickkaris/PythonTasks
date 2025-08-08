class BankAccount:
    balance = 0
    def __init__(self, account_number):
        self.account_number = account_number

    def deposit(self):
        amount = float(input("Enter your deposit amount: "))
        self.balance = self.balance+ amount
        return f"You deposited: {amount}"
    def withdraw(self):
        amount = float(input("Enter your withdrawal amount: "))
        if amount < self.balance:
            self.balance = self.balance - amount
            return f"You have withdrawn: {amount}"
        else:
            return "You don't have enough money in your account."
    def get_balance(self):
        return f"Your current balance is: {self.balance}"


account1 = BankAccount(11236334)
print(account1.get_balance())
print(account1.deposit())
print(account1.get_balance())
print(account1.withdraw())
print(account1.get_balance())

