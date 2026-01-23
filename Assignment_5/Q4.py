"""
Assignment 5 - Question 4
Write a program to read a text file line by line and count: L1, L2 • The total number of lines. • The total number of words. • The total number of characters. Print these counts as the output. Input: Python is great. It makes coding simple. Output: Number of lines: 2 Number of words: 6 Number of characters: 38
"""

# Solution for Question 4

def main():
    """Main function for Question 4"""
    print("Count Lines, Words, and Characters in File")
    print("="*60)
    
    # Create a sample file for testing
    filename = "sample_text.txt"
    sample_text = """Python is great.
It makes coding simple."""
    
    # Write sample text to file
    with open(filename, 'w') as file:
        file.write(sample_text)
    
    print(f"Sample file '{filename}' created.\n")
    
    # Read file and count lines, words, and characters
    line_count = 0
    word_count = 0
    char_count = 0
    
    with open(filename, 'r') as file:
        for line in file:
            line_count += 1
            words = line.split()
            word_count += len(words)
            char_count += len(line)
    
    # Display counts
    print(f"File: {filename}")
    print(f"Contents:")
    with open(filename, 'r') as file:
        print(file.read())
    
    print("\n" + "="*60)
    print("Statistics:")
    print("="*60)
    print(f"Number of lines: {line_count}")
    print(f"Number of words: {word_count}")
    print(f"Number of characters: {char_count}")

if __name__ == "__main__":
    main()
