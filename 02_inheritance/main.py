class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def greet(self):
        return f"Hello, I'm {self.name}"


# Inheritance
class Admin(User):
    def __init__(self, id, name, permits):
        super().__init__(id, name) # Call the User constructor
        self.permits = permits

    def show_permits(self):
        return f"Permits: {', '.join(self.permits)}"


admin = Admin(1, "Bryan", ["create", "delete", "update"])
print(admin.greet())
print(admin.show_permits())
