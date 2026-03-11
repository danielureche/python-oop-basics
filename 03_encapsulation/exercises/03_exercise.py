class Account:
    def __init__(self, balance):
        self.__balance = balance

    # getter
    def get_balance(self):
        return self.__balance

    # setter
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")

account = Account(100)
print(account.get_balance())

account.set_balance(200)
print(account.get_balance())

account.set_balance(-50)
print(account.get_balance())
