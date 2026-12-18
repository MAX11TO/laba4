class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

class Dog(Animal):
    def speak(self):
        return f"{self.name} barks."

class Cat(Animal):
    def speak(self):
        return f"{self.name} meows."
    
def animal_sound(animal):
    print(animal.speak())

dog = Dog("Bud")
cat = Cat("Kit")

animal_sound(dog)
animal_sound(cat)