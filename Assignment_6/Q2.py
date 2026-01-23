"""
Assignment 6 - Question 2
Create a class called Animal with an __init__ method. The constructor should take L1, L2 name and species as arguments and assign them to instance variables of the object. Add a __str__ method to the class which should return a string in the format "Lucy(Cat)". When an Animal object is printed, it should display the name and species in a readable format.
"""

# Solution for Question 2

class Animal:
    """Class to represent an animal with name and species"""
    
    def __init__(self, name, species):
        """Initialize animal with name and species"""
        self.name = name
        self.species = species
    
    def __str__(self):
        """Return string representation in format 'Name(Species)'"""
        return f"{self.name}({self.species})"


def main():
    """Main function for Question 2"""
    # Create Animal objects
    animal1 = Animal("Lucy", "Cat")
    animal2 = Animal("Max", "Dog")
    animal3 = Animal("Buddy", "Parrot")
    
    # Print animal objects
    print("Animal 1:", animal1)
    print("Animal 2:", animal2)
    print("Animal 3:", animal3)

if __name__ == "__main__":
    main()
