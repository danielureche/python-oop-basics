# Encapsulation with @property

class Account:
    def __init__(self, balance):
        self.__balance = balance # private

    # Getter
    @property
    def balance(self):
        return self.__balance

    # Setter
    @balance.setter
    def balance(self, amount):
        print("Assigning balance...")
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")

    #Delete (optional) 
    @balance.deleter 
    def balance(self): 
        print("Deleting balance...") 
        del self.__balance
        
account = Account(1000)
print(account.balance)  # read the balance (as an attribute), call the getter

account.balance = 2000  # modifies it (call the setter)
print(account.balance)

del account.balance # call the deleter

# cuenta.saldo = -200  # ValueError
