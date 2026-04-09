# Abstraction means hiding the complex details 
# and setting rules for other classes to follow.

from abc import ABC, abstractmethod

# This is an abstract class. We just define "what" to do, but not "how".
class Vehicle(ABC):
    def __init__(self, brand):
        self.brand = brand

    @abstractmethod
    def move(self, destination):
        # We don't write any code here. Subclasses MUST provide the code.
        pass

# The actual implementation happens here
class Car(Vehicle):
    # Car must provide its own code for 'move'
    def move(self, destination):
        print(f"The {self.brand} car is driving to {destination}.")

class Boat(Vehicle):
    def move(self, destination):
        print(f"The {self.brand} boat is sailing to {destination}.")

# Create objects using the 'brand' parameter
my_car = Car("Toyota")
my_boat = Boat("Yamaha")

# Use the methods using the 'destination' parameter
my_car.move("the store")
my_boat.move("the island")
