"""
Assignment 6 - Question 3
Write a Python program using two classes, Person and College, to demonstrate object L2, L3 composition. The College class should create two Person objects inside its constructor, one with gender "female" and the other with "male". Create a College object and print the gender of both students.
"""

# Solution for Question 3

class Person:
    """Class to represent a person with gender"""
    
    def __init__(self, gender):
        """Initialize person with gender"""
        self.gender = gender


class College:
    """Class to represent a college that contains Person objects (composition)"""
    
    def __init__(self):
        """Initialize college with two Person objects"""
        # Creating two Person objects - demonstrating composition
        self.student1 = Person("female")
        self.student2 = Person("male")
    
    def display_students(self):
        """Display gender of both students"""
        print(f"Student 1 gender: {self.student1.gender}")
        print(f"Student 2 gender: {self.student2.gender}")


def main():
    """Main function for Question 3"""
    # Create College object
    college = College()
    
    # Print gender of both students
    print("College Student Details:")
    college.display_students()

if __name__ == "__main__":
    main()
