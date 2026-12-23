# Python Encapsulation

class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    # Getter method
    def get_balance(self):
        return self.__balance

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful!")
        else:
            print("Invalid deposit amount!")

    # Withdraw method
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount!")


account = BankAccount("Adityaraj", 5000)

print("Account Holder:", account.account_holder)
print("Initial Balance:", account.get_balance())

account.deposit(1000)
account.withdraw(2000)

print("Final Balance:", account.get_balance())
