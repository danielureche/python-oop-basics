# 🐍 Basic Object-Oriented Programming in Python

A Python exercise series covering the three core pillars of OOP: **classes & instances**, **inheritance**, and **encapsulation** — building up to a mini project that combines all concepts.

---

## 📁 Project Structure

```
python_oop_basics/
├── 01_classes_and_instances/
│   └── main.py                  # Basic class definition and object creation
├── 02_inheritance/
│   └── main.py                  # Class inheritance and method overriding
└── 03_encapsulation/
    ├── exercises/
    │   ├── 01_exercise.py       # Access levels: public, protected, private
    │   ├── 02_exercise.py       # Private attributes in inheritance
    │   ├── 03_exercise.py       # Manual getters and setters
    │   └── 04_exercise.py       # @property decorator
    └── mini_project/
        ├── account.py           # BankAccount class with full encapsulation
        └── main.py              # Entry point for the mini project
```

---

## 📚 Module Breakdown

### 01 — Classes and Instances

Introduces the basics of defining a class and creating objects from it.

**`User` class:**
| Member | Type | Description |
|---|---|---|
| `id` | attribute | Unique user identifier |
| `name` | attribute | User's name |
| `greet()` | method | Returns a greeting string |

```python
user1 = User(1, "Bryan")
print(user1.greet())  # Hello, I'm Bryan
```

---

### 02 — Inheritance

Extends the `User` class with an `Admin` subclass that adds role-specific behavior.

**`Admin(User)` class:**
| Member | Type | Description |
|---|---|---|
| `permits` | attribute | List of permission strings |
| `show_permits()` | method | Returns a formatted list of permissions |
| `greet()` | inherited | Reused from `User` via `super()` |

```python
admin = Admin(1, "Bryan", ["create", "delete", "update"])
print(admin.greet())         # Hello, I'm Bryan
print(admin.show_permits())  # Permits: create, delete, update
```

---

### 03 — Encapsulation

Four progressive exercises covering access levels, getters/setters, and the `@property` decorator, followed by a mini project.

#### Exercise 1 — Access Levels (`exercises/01_exercise.py`)

Demonstrates the three levels of attribute visibility in Python:

| Prefix | Level | Example |
|---|---|---|
| none | Public | `self.account_holder` |
| `_` | Protected | `self._balance` |
| `__` | Private | `self.__password` |

#### Exercise 2 — Private Inheritance (`exercises/02_exercise.py`)

Shows that **name-mangled attributes** (`__attr`) are not directly accessible in subclasses. `Cat` inherits from `Animal` but cannot access `__age` directly — it must use a method defined in the parent class.

#### Exercise 3 — Getters and Setters (`exercises/03_exercise.py`)

Implements explicit `get_balance()` and `set_balance()` methods to safely read and validate private attributes.

```python
account.set_balance(-50)  # Prints "Invalid balance", rejects the change
```

#### Exercise 4 — `@property` Decorator (`exercises/04_exercise.py`)

Replaces manual getters/setters with Python's `@property` syntax for cleaner, more Pythonic access control. Also demonstrates `@balance.deleter`.

```python
account.balance = 2000  # calls the setter
print(account.balance)  # calls the getter
del account.balance     # calls the deleter
```

---

## 🏦 Mini Project — Bank Account with Transaction History

A complete `BankAccount` class that combines all encapsulation techniques.

**Files:** `03_encapsulation/mini_project/account.py` and `mini_project/main.py`

### Features

| Feature | Implementation |
|---|---|
| Private balance | `__balance` with `@property` getter/setter |
| Validated deposits | `deposit(amount)` — rejects non-positive values |
| Validated withdrawals | `withdraw(amount)` — rejects overdrafts |
| Immutable history | `history` returns a `tuple` copy of `__history` |
| Auto-recorded transactions | Private `__register_transaction()` called internally |

### Transaction History Format

Each entry in the history is a dictionary:

```python
{
    "date":    "2024-01-15 10:45:00",
    "type":    "DEPOSIT",       # or "WITHDRAW"
    "amount":  500,             # negative for withdrawals
    "balance": 1500             # balance after the operation
}
```

### Example Usage

```python
account = BankAccount("Bryan", 1000)
account.deposit(500)
account.withdraw(200)

try:
    account.balance = -100      # raises ValueError
except ValueError as e:
    print(f"Error: {e}")

for entry in account.history:
    print(entry)
```

---

## 📚 Key Concepts Summary

| Concept | Description |
|---|---|
| `__init__` | Constructor — initializes instance attributes |
| `self` | Reference to the current instance |
| `super()` | Calls the parent class constructor or methods |
| `_attr` | Convention for protected attributes (accessible but discouraged externally) |
| `__attr` | Name mangling — truly private, inaccessible outside the class |
| `@property` | Turns a method into a readable attribute |
| `@attr.setter` | Defines write logic for a `@property` |
| `@attr.deleter` | Defines delete logic for a `@property` |
