import datetime

class BankAccount:
    def __init__(self, account_holder, initial_balance = 0):
        self.account_holder = account_holder
        self.__balance = initial_balance
        self.__history = []               # private: list of transactions

    # ---------- BALANCE ----------
    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("The balance cannot be negative")
        self.__balance = value


    # ---------- H I S T O R Y ----------
    @property
    def history(self):
        return tuple(self.__history)  # return immutable copy

     # ---------- M E T H O D S----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("The deposit must be positive")
        self.__balance += amount
        self.__register_transaction("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("The withdrawal must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount
        self.__register_transaction("WITHDRAW", -amount)

    # ---------- P R I V A T E ----------
    def __register_transaction(self, type, amount):
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__history.append({
            "date": date,
            "type": type,
            "amount": amount,
            "balance": self.__balance
        })
