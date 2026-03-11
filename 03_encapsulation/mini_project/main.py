from account import BankAccount

account = BankAccount("Bryan", 1000)

# Create account
print(f"Initial balance: {account.balance}")

# Deposit
account.deposit(500)
print(f"After deposit: {account.balance}")

# Withdraw
account.withdraw(200)
print(f"After withdrawal: {account.balance}")

# Try assigning a balance directly
try:
    account.balance = -100
except ValueError as e:
    print(f"Error: {e}")


# View history (read-only)
print("\n Transaction history:")
for mov in account.history:
    print(mov)
