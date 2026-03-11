class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder # public
        self._balance = balance              # protected
        self.__password = "1234"             # private

    def deposit(self, amount):
        self._balance += amount

    def withdraw(self, amount):
        if(amount <= self._balance):
            self._balance -= amount
            return True
        return False

    def show_balance(self):
        return f"Balance: {self._balance}"

    def __show_password(self): # private method
        return self.__password


account = BankAccount("Ana", 1000)
account.deposit(500)
print(account.show_balance())
    
# Access to attributes
print(account.account_holder)
print(account._balance)
