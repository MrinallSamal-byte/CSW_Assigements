"""
Assignment 5 - Question 5
Write a Python program that demonstrates the use of a file pointer (seek()). The L2, L3 program should: • Open a text file, • Read the first 10 characters, • Move the file pointer back to the beginning, • Read and print the entire file. Input: Hello Python World! Output: First 10 characters: Hello Pyth Full file contents after seek(): Hello Python World!
"""

# Solution for Question 5

def main():
    """Main function for Question 5"""
    print("File Pointer (seek()) Demo")
    print("="*60)
    
    filename = "seek_demo.txt"
    content = "Hello Python World!"
    
    # Create file with content
    with open(filename, 'w') as file:
        file.write(content)
    
    print(f"File '{filename}' created with content: {content}\n")
    
    # Open file and demonstrate seek()
    with open(filename, 'r') as file:
        # Read first 10 characters
        first_10 = file.read(10)
        print(f"First 10 characters: {first_10}")
        
        # Check current pointer position
        current_pos = file.tell()
        print(f"Current file pointer position: {current_pos}")
        
        # Move pointer back to beginning
        file.seek(0)
        print(f"\nFile pointer moved back to beginning (position 0)")
        
        # Read entire file
        full_content = file.read()
        print(f"\nFull file contents after seek():")
        print(full_content)
    
    # Additional demonstration
    print("\n" + "="*60)
    print("Additional seek() Operations:")
    print("="*60)
    
    with open(filename, 'r') as file:
        # Seek to position 6
        file.seek(6)
        print(f"After seek(6): {file.read()}")
        
        # Seek to position 0 again
        file.seek(0)
        # Read 5 characters
        print(f"After seek(0) and read(5): {file.read(5)}")

if __name__ == "__main__":
    main()
