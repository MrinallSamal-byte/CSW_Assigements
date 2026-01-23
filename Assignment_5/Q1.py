"""
Assignment 5 - Question 1
Write a Python program to create a text file named students.txt and store the names of L1, L2 five students in it. After writing, open the file in read mode and display its contents on the screen. Your program should ensure proper file handling (open, write, read, and close). Use the with keyword for safer file operations. Input: ["Alice", "Bob", "Charlie", "David", "Eva"] Output: File 'students.txt' created successfully. Contents of the file: Alice Bob Charlie David Eva.
"""

# Solution for Question 1

def main():
    """Main function for Question 1"""
    print("Create and Read Text File")
    print("="*60)
    
    # List of student names
    students = ["Alice", "Bob", "Charlie", "David", "Eva"]
    
    filename = "students.txt"
    
    # Write students to file using 'with' statement
    with open(filename, 'w') as file:
        for student in students:
            file.write(student + '\n')
    
    print(f"File '{filename}' created successfully.\n")
    
    # Read and display file contents
    print(f"Contents of the file:")
    with open(filename, 'r') as file:
        contents = file.read()
        print(contents)

if __name__ == "__main__":
    main()
