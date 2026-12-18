class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")
    def get_balance(self):
        return self.__balance

account = BankAccount("111111", 1200)
account.deposit(500)  
print(account.get_balance())  