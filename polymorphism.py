# Polymorphism means "many forms". 
# The same method behaves differently depending on the object.

class Cat:
    def __init__(self, name):
        self.name = name

    # Takes an extra parameter 'times'
    def sound(self, times):
        print(f"{self.name} says Meow! " * times)

class Cow:
    def __init__(self, name):
        self.name = name

    def sound(self, times):
        print(f"{self.name} says Moo! " * times)

# Create objects
my_cat = Cat("Whiskers")
my_cow = Cow("Bessie")

# Both have a "sound()" method that takes a 'times' parameter, 
# but the output form is different
my_cat.sound(2)
my_cow.sound(1)
