# Parent class
class Animal:
    # Using __init__ to accept the 'name' parameter
    def __init__(self, name):
        self.name = name

    # A method that takes an extra parameter 'food_type'
    def eat(self, food_type):
        print(f"{self.name} is eating {food_type}.")

# Child class (inherits from Animal)
class Dog(Animal):
    # Dog inherits __init__ from Animal, so it also takes a 'name'
    
    def bark(self):
        print(f"{self.name} says: Woof!")

# Create a Dog object and pass the 'name' parameter
my_dog = Dog("Buddy")

# Using the dog's own method
my_dog.bark()
# Using the method inherited from the Animal class with a parameter
my_dog.eat("dog food")
