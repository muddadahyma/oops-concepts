# Encapsulation means hiding data inside the class 
# so it cannot be accessed directly from the outside.

class Student:
    # We pass the 'name' and 'score' when creating the object
    def __init__(self, name, score):
        self.name = name
        # We start the variable name with __ (double underscore) to hide it (make it private)
        self.__score = score 

    # We provide a public method to safely view the hidden score
    def show_score(self):
        print(f"{self.name}'s score is: {self.__score}")

    # We can also provide a public method to change the hidden score safely
    def update_score(self, points_to_add):
        self.__score += points_to_add
        print(f"Added {points_to_add} points. New score: {self.__score}")

student1 = Student("Alice", 85)

# Correct ways to interact with the score
student1.show_score()

# Passing a parameter to update the hidden score
student1.update_score(10)

# Trying to print student1.__score directly would crash the program!
