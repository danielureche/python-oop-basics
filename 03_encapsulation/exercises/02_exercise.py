class Animal:
    def __init__(self, specie, age):
        self.__specie = specie
        self.__age = age

    def info(self):
        return f"{self.__specie} of {self.__age} age"

class Cat(Animal):
    def meow(self):
        # This fails because __age is hidden
        # return f"Meow, I'm {self.__age} years old"
        return "Miaau!"

cat = Cat("Siames", 1)
print(cat.info()) # It works because it uses Animal's method
print(cat.meow()) # It works
