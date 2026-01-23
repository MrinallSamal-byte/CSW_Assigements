"""
Assignment 6 - Question 9
Create a Python program for a university student record system using encapsulation. L3, L4 Define a Student class with attributes name, roll_no, and a private variable __marks. Provide a setter method that assigns marks only if they are between 0 and 100, and a getter method to access them. Based on the marks, automatically calculate the grade (A, B, C, D, E, or F). Include a method show_details() to display the student’s name, roll number, marks, and grade. Create multiple student objects, set their marks using the setter method, and display their details.
"""

# Solution for Question 9

class Student:
    """Class to represent a student with encapsulation"""
    
    def __init__(self, name, roll_no):
        """Initialize student with name and roll number"""
        self.name = name
        self.roll_no = roll_no
        self.__marks = 0  # Private variable
    
    def set_marks(self, marks):
        """Setter method to set marks with validation"""
        if 0 <= marks <= 100:
            self.__marks = marks
            return True
        else:
            print(f"Invalid marks: {marks}. Marks must be between 0 and 100.")
            return False
    
    def get_marks(self):
        """Getter method to access marks"""
        return self.__marks
    
    def calculate_grade(self):
        """Calculate grade based on marks"""
        marks = self.__marks
        if marks >= 90:
            return 'A'
        elif marks >= 80:
            return 'B'
        elif marks >= 70:
            return 'C'
        elif marks >= 60:
            return 'D'
        elif marks >= 50:
            return 'E'
        else:
            return 'F'
    
    def show_details(self):
        """Display student details"""
        grade = self.calculate_grade()
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_no}")
        print(f"Marks: {self.__marks}")
        print(f"Grade: {grade}")
        print("-" * 50)


def main():
    """Main function for Question 9"""
    print("University Student Record System")
    print("=" * 60)
    
    # Create multiple student objects
    student1 = Student("Alice Johnson", "CS101")
    student2 = Student("Bob Smith", "CS102")
    student3 = Student("Charlie Brown", "CS103")
    student4 = Student("Diana Prince", "CS104")
    
    # Set marks using setter method
    student1.set_marks(95)
    student2.set_marks(82)
    student3.set_marks(67)
    student4.set_marks(45)
    
    # Try setting invalid marks
    print("\nAttempting to set invalid marks:")
    student1.set_marks(150)  # Should fail
    
    # Display details of all students
    print("\n" + "=" * 60)
    print("Student Details:")
    print("=" * 60)
    student1.show_details()
    student2.show_details()
    student3.show_details()
    student4.show_details()

if __name__ == "__main__":
    main()
