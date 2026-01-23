"""
Assignment 5 - Question 3
Write a program that uses the with keyword to handle files safely. The program L1, L2 should open a file called poem.txt, write a short poem into it, and then automatically close the file without explicitly calling close(). After writing, reopen the file in read mode and print the poem line by line. Input:Roses are red, Violets are blue, Python is fun, And so are you. Output: Poem written to file successfully. Reading back from poem.txt: Roses are red, Violets are blue, Python is fun, And so are you.
"""

# Solution for Question 3

def main():
    """Main function for Question 3"""
    print("Safe File Handling with 'with' Keyword")
    print("="*60)
    
    filename = "poem.txt"
    
    # Poem to write
    poem = """Roses are red,
Violets are blue,
Python is fun,
And so are you."""
    
    # Write poem to file using 'with' keyword
    # File is automatically closed when exiting the 'with' block
    with open(filename, 'w') as file:
        file.write(poem)
    
    print(f"Poem written to file successfully.")
    
    # Read poem back line by line
    print(f"\nReading back from {filename}:")
    with open(filename, 'r') as file:
        for line in file:
            print(line.rstrip())  # rstrip() removes trailing newline
    
    print("\n" + "="*60)
    print("Note: The file was automatically closed without calling close()")
    print("This is the benefit of using the 'with' statement!")

if __name__ == "__main__":
    main()
