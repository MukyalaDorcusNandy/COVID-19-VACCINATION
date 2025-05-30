#real world scenerios
#Bank Accounts: saving account and current account inherit from bank account

#deposit, withdraw, display balance, types of accounts

#super class
# Real-world scenario: Bank Accounts

# Super class
class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds.")

    def display_balance(self):
        print(f"Account {self.account_number} Balance: {self.balance}")

# Subclass: Savings Account
class SavingAccount(BankAccount):
    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest of {interest} added. New balance: {self.balance}")

# Subclass: Current Account
class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance, overdraft_limit):
        super().__init__(account_number, balance)
        self.overdraft_limit = overdraft_limit

    # override withdraw to allow overdraft
    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Exceeded the overdraft limit.")

# Test the classes
saving = SavingAccount("SAVO55555", 100000, 5)
current = CurrentAccount("CUR05777", 50000, 10000)  # overdraft limit corrected

# TEST: display balances
saving.display_balance()
saving.add_interest()
saving.withdraw(20000)
print("------")

current.display_balance()
current.withdraw(70000)  # this uses overdraft
current.withdraw(45000)  # might exceed overdraft limit
