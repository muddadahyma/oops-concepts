# A Class is a blueprint for objects
class Car:
    # __init__ is called when we create an object. 
    # 'self' refers to the object being created.
    # 'color' and 'brand' are other parameters we pass in.
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    # A method using the 'self' parameters
    def start_engine(self):
        print(f"The {self.color} {self.brand} engine started! Vroom vroom!")

# Creating two different objects by passing 'color' and 'brand'
my_car = Car("Red", "Toyota")
your_car = Car("Blue", "Ford")

# Using the objects
my_car.start_engine()
your_car.start_engine()
