class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
    
    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"BankAccount(owner={self.owner}, balance={self.balance})"


# example
account = BankAccount("John Doe", 100)
print(account)
account.deposit(50)
print(account.get_balance())
account.withdraw(20)
print(account.get_balance())
