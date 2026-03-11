class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def greet(self):
        return f"Hello, I'm {self.name}"


#Create instances
user1 = User(1, "Bryan")
user2 = User(2, "Ana")

print(user1.greet())
print(user2.greet())
