"""
Assignment 5 - Question 6
(a) Write a Python code that asks the user to enter a diary note and then attempts to L2, L3 create a text file named "diary.txt". Before writing, the program must check whether the file already exists; if it does, display a message informing the user that the file already exists and avoid overwriting any previous content. If the file does not exist, the program should create it and write the current date followed by the user's diary entry. (b) In a second part, write another Python code that attempts to open and read the contents of "diary.txt", displaying its full content on the screen; if the file is missing, the program should handle the error gracefully by printing an appropriate message such as "File not found. Please check the name.". Ensure both programs use proper file handling (including the with statement) and exception handling techniques.Q7. Write a Python program that performs direct binary read and write operations using L2, L3 the struct module. The program should save a list of integers into a binary file and then read them back to confirm correctness. Input: [10, 20, 30, 40, 50] Output: Integers written to binary file successfully. Integers read from file: [10, 20, 30, 40, 50].
"""

# Solution for Question 6

import os
from datetime import datetime

def create_diary_entry():
    """Part (a): Create diary entry with existence check"""
    print("Part (a): Create Diary Entry")
    print("="*60)
    
    filename = "diary.txt"
    
    # Check if file already exists
    if os.path.exists(filename):
        print(f"The file '{filename}' already exists!")
        print("Cannot overwrite existing diary entries.")
        return
    
    # Get user input
    note = input("Enter your diary note: ")
    
    # Write to file with current date
    with open(filename, 'w') as file:
        current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"Date: {current_date}\n")
        file.write(f"{note}\n")
    
    print(f"\nDiary entry saved successfully to '{filename}'!")

def read_diary():
    """Part (b): Read diary entry with error handling"""
    print("\nPart (b): Read Diary Entry")
    print("="*60)
    
    filename = "diary.txt"
    
    try:
        with open(filename, 'r') as file:
            print(f"\nContents of '{filename}':")
            print("="*60)
            content = file.read()
            print(content)
    
    except FileNotFoundError:
        print(f"File not found. Please check the name.")
        print(f"The file '{filename}' does not exist.")
    
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    """Main function for Question 6"""
    print("Diary Management System")
    print("="*60)
    
    while True:
        print("\nOptions:")
        print("1. Create diary entry")
        print("2. Read diary")
        print("3. Delete diary (for testing)")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            create_diary_entry()
        elif choice == '2':
            read_diary()
        elif choice == '3':
            # Delete diary for testing purposes
            if os.path.exists("diary.txt"):
                os.remove("diary.txt")
                print("Diary deleted successfully!")
            else:
                print("No diary file to delete.")
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
