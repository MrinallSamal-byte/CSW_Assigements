"""
Assignment 7 - Question 3
Calculates frequency of each letter (frequency / 100) -END-
"""

# Solution for Question 3

def main():
    """Main function for Question 3"""
    import random
    import string
    from collections import Counter
    
    # Generate 100 random letters
    letters = [random.choice(string.ascii_lowercase) for _ in range(100)]
    
    # Count how many times each letter appears
    letter_counts = Counter(letters)
    
    # Calculate frequency (count / 100)
    letter_frequencies = {letter: count / 100 for letter, count in letter_counts.items()}
    
    print("Letter frequencies (count / 100):")
    print("-" * 40)
    for letter in sorted(letter_frequencies.keys()):
        print(f"{letter}: {letter_frequencies[letter]:.2f}")
    
    print("\n" + "=" * 40)
    print(f"Total frequency: {sum(letter_frequencies.values()):.2f}")
    
    return letter_frequencies

if __name__ == "__main__":
    main()
