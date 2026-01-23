"""
Assignment 7 - Question 2
Counts how many times each letter appears
"""

# Solution for Question 2

def main():
    """Main function for Question 2"""
    import random
    import string
    from collections import Counter
    
    # Generate 100 random letters
    letters = [random.choice(string.ascii_lowercase) for _ in range(100)]
    
    # Count how many times each letter appears
    letter_counts = Counter(letters)
    
    print("Letter counts:")
    print("-" * 40)
    for letter in sorted(letter_counts.keys()):
        print(f"{letter}: {letter_counts[letter]}")
    
    print("\n" + "=" * 40)
    print(f"Total letters: {sum(letter_counts.values())}")
    
    return letter_counts

if __name__ == "__main__":
    main()
