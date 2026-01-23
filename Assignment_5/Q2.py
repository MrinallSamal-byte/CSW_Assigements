"""
Assignment 5 - Question 2
Write a Python program to demonstrate file exception handling. The program should L1, L2 attempt to open a file named data.txt. If the file does not exist, display an error message like “Error: File not found.” instead of crashing. If the file exists, print its contents. Input: Case 1: data.txt does not exist Case 2: data.txt contains → Python is powerful. Output: Case 1: Error: File not found. Case 2: File opened successfully. Contents of data.txt: Python is powerful.
"""

# Solution for Question 2

import os

def main():
    """Main function for Question 2"""
    print("File Exception Handling Demo")
    print("="*60)
    
    filename = "data.txt"
    
    try:
        # Attempt to open the file
        with open(filename, 'r') as file:
            print(f"File opened successfully.")
            print(f"\nContents of {filename}:")
            contents = file.read()
            print(contents)
    
    except FileNotFoundError:
        print(f"Error: File not found.")
        print(f"The file '{filename}' does not exist in the current directory.")
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    
    # Demo: Create the file if it doesn't exist (for testing)
    print("\n" + "="*60)
    print("Demo: Creating the file for testing...")
    print("="*60)
    
    with open(filename, 'w') as file:
        file.write("Python is powerful.")
    
    print(f"\nFile '{filename}' created. Now retrying to read...")
    
    try:
        with open(filename, 'r') as file:
            print(f"File opened successfully.")
            print(f"\nContents of {filename}:")
            contents = file.read()
            print(contents)
    except FileNotFoundError:
        print(f"Error: File not found.")
    
    # Clean up (optional)
    # os.remove(filename)

if __name__ == "__main__":
    main()
