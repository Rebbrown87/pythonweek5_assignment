# Parent class
class Animal:
    def move(self):
        pass  # Will be overridden by subclasses


# Child classes
class Snake(Animal):
    def move(self):
        return "Slithering 🐍"


class Cheetah(Animal):
    def move(self):
        return "Running very fast 🐆"


class Bird(Animal):
    def move(self):
        return "Flying 🐦"


class Fish(Animal):
    def move(self):
        return "Swimming 🐠"


# Using polymorphism
animals = [Snake(), Cheetah(), Bird(), Fish()]

for a in animals:
    print(a.move())
