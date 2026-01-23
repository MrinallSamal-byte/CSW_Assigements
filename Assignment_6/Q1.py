"""
Assignment 6 - Question 1
Write a Python program using a Student class that stores a student’s name and roll L1, L2 number. The program should allow the user to enter how many students they want to add, take the details (name and roll) for each student through keyboard input, create a Student object for every entry, store all objects inside a list, and finally display the details of all students using a loop.
"""

# Solution for Question 1

class Student:
    """Class to represent a student with name and roll number"""
    
    def __init__(self, name, roll_number):
        """Initialize student with name and roll number"""
        self.name = name
        self.roll_number = roll_number
    
    def display(self):
        """Display student details"""
        print(f"Name: {self.name}, Roll Number: {self.roll_number}")


def main():
    """Main function for Question 1"""
    students = []
    
    # Get number of students from user
    try:
        num_students = int(input("Enter the number of students: "))
        
        # Take details for each student
        for i in range(num_students):
            print(f"\nEnter details for Student {i + 1}:")
            name = input("Enter name: ")
            roll_number = input("Enter roll number: ")
            
            # Create Student object and add to list
            student = Student(name, roll_number)
            students.append(student)
        
        # Display details of all students
        print("\n" + "="*50)
        print("Details of all students:")
        print("="*50)
        for student in students:
            student.display()
            
    except ValueError:
        print("Invalid input! Please enter a valid number.")

if __name__ == "__main__":
    main()
